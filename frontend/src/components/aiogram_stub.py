"""Soxta aiogram + test harness — faqat brauzerда (Pyodide) mashqlarni avtomatik tekshirish uchun.
Haqiqiy aiogram EMAS: Telegram'ga ulanmaydi. Handlerlar, filtrlar, FSM, media, middleware va javoblarni
yozib boradi, so'ng soxta xabar/callback "yuborib" natijani tekshiradi.
Bu fayl Pyodide'да exec qilinadi; u sys.modules ga aiogram.*, dotenv va soxta sqlalchemy modullarini o'rnatadi.
"""
import os
import sys
import types as _t
import inspect


# ============================ F: magic filter ============================
class _Pred:
    def __init__(self, fn, desc="pred"):
        self.fn = fn
        self.desc = desc

    def __call__(self, event):
        try:
            return bool(self.fn(event))
        except Exception:
            return False

    def __invert__(self):
        return _Pred(lambda e: not self(e), "~" + self.desc)

    def __or__(self, other):
        o = _as_pred(other)
        return _Pred(lambda e: self(e) or o(e), self.desc + "|" + o.desc)

    def __and__(self, other):
        o = _as_pred(other)
        return _Pred(lambda e: self(e) and o(e), self.desc + "&" + o.desc)


def _as_pred(x):
    if isinstance(x, _Pred):
        return x
    if isinstance(x, _Magic):
        return x._pred()
    if callable(x):
        return _Pred(x, "fn")
    return _Pred(lambda e: bool(x), "const")


class _Magic:
    """F.text, F.text == 'x', F.text.lower(), F.text.contains('x'), F.photo, ~F..., F.a | F.b"""
    def __init__(self, path=(), ops=()):
        self._path = path
        self._ops = ops

    def __getattr__(self, name):
        if name.startswith("_"):
            raise AttributeError(name)
        return _Magic(self._path + (name,), self._ops)

    def _extract(self, event):
        v = event
        for p in self._path:
            v = getattr(v, p, None)
            if v is None:
                break
        for kind, arg in self._ops:
            if v is None:
                return None
            if kind == "lower":
                v = v.lower() if isinstance(v, str) else v
        return v

    def lower(self):
        return _Magic(self._path, self._ops + (("lower", None),))

    def contains(self, s):
        return _Pred(lambda e: isinstance(self._extract(e), str) and s in self._extract(e), "contains")

    def startswith(self, s):
        return _Pred(lambda e: isinstance(self._extract(e), str) and self._extract(e).startswith(s), "startswith")

    def in_(self, items):
        return _Pred(lambda e: self._extract(e) in items, "in")

    def __eq__(self, other):
        return _Pred(lambda e: self._extract(e) == other, "eq")

    def __ne__(self, other):
        return _Pred(lambda e: self._extract(e) != other, "ne")

    def _pred(self):
        return _Pred(lambda e: bool(self._extract(e)), "truthy:" + ".".join(self._path))

    def __call__(self, event):
        return self._pred()(event)

    def __invert__(self):
        return ~self._pred()

    def __or__(self, other):
        return self._pred() | other

    def __hash__(self):
        return id(self)


F = _Magic()


# ============================ types ============================
class User:
    def __init__(self, id=1, first_name="User", username=None):
        self.id = id
        self.first_name = first_name
        self.username = username


class Chat:
    def __init__(self, id=1, type="private"):
        self.id = id
        self.type = type


class _Photo:
    def __init__(self, file_id):
        self.file_id = file_id


class _Doc:
    def __init__(self, file_id="doc1", file_name="fayl.pdf"):
        self.file_id = file_id
        self.file_name = file_name


class Message:
    def __init__(self, text=None, from_user=None, chat=None, photo=None, document=None, bot=None):
        self.text = text
        self.from_user = from_user or User()
        self.chat = chat or Chat()
        self.photo = photo
        self.document = document
        self.bot = bot
        self.rec = {"answers": [], "edits": [], "photos": [], "docs": []}

    async def answer(self, text="", **kw):
        self.rec["answers"].append({"text": text, "kw": kw})

    async def answer_photo(self, photo=None, caption=None, **kw):
        self.rec["photos"].append({"photo": photo, "caption": caption})

    async def answer_document(self, document=None, caption=None, **kw):
        self.rec["docs"].append({"document": document, "caption": caption})

    async def edit_text(self, text="", **kw):
        self.rec["edits"].append({"text": text, "kw": kw})

    async def reply(self, text="", **kw):
        self.rec["answers"].append({"text": text, "kw": kw})


class CallbackQuery:
    def __init__(self, data=None, from_user=None, message=None, bot=None):
        self.data = data
        self.from_user = from_user or User()
        self.message = message or Message(bot=bot)
        self.bot = bot
        self.rec = {"answered": False, "answer_text": None, "alert": False}

    async def answer(self, text=None, show_alert=False, **kw):
        self.rec["answered"] = True
        self.rec["answer_text"] = text
        self.rec["alert"] = show_alert


class KeyboardButton:
    def __init__(self, text="", **kw):
        self.text = text


class ReplyKeyboardMarkup:
    def __init__(self, keyboard=None, resize_keyboard=False, one_time_keyboard=False, **kw):
        self.keyboard = keyboard or []
        self.resize_keyboard = resize_keyboard
        self.one_time_keyboard = one_time_keyboard


class ReplyKeyboardRemove:
    def __init__(self, **kw):
        self.remove = True


class InlineKeyboardButton:
    def __init__(self, text="", callback_data=None, url=None, **kw):
        self.text = text
        self.callback_data = callback_data
        self.url = url


class InlineKeyboardMarkup:
    def __init__(self, inline_keyboard=None, **kw):
        self.inline_keyboard = inline_keyboard or []


class FSInputFile:
    def __init__(self, path="", **kw):
        self.path = path


class BotCommand:
    def __init__(self, command="", description="", **kw):
        self.command = command
        self.description = description


class ErrorEvent:
    def __init__(self, exception=None):
        self.exception = exception


# ============================ Bot ============================
class Bot:
    def __init__(self, token=None, **kw):
        self.token = token
        self.sent = []
        self.commands = None

    async def send_message(self, chat_id, text="", **kw):
        self.sent.append({"chat_id": chat_id, "text": text, "kw": kw})

    async def delete_webhook(self, **kw):
        pass

    async def set_my_commands(self, commands, **kw):
        self.commands = commands


# ============================ filters ============================
class BaseFilter:
    async def __call__(self, *a, **kw):
        return True


class Command:
    def __init__(self, *commands, **kw):
        self.commands = [c.lstrip("/") for c in commands]

    def __call__(self, event):
        t = getattr(event, "text", None)
        if not t or not t.startswith("/"):
            return False
        word = t[1:].split()[0].split("@")[0] if len(t) > 1 else ""
        return word in self.commands


class CommandStart:
    def __call__(self, event):
        t = getattr(event, "text", None)
        return bool(t) and (t == "/start" or t.startswith("/start "))


class StateFilter:
    def __init__(self, *states):
        self.states = states

    def __call__(self, event):
        cur = _storage.get(_uid(event))
        if "*" in self.states:
            return True
        return cur in self.states


# ============================ FSM ============================
class State:
    def __init__(self):
        self._name = None

    def __set_name__(self, owner, name):
        self._name = f"{owner.__name__}:{name}"

    def __repr__(self):
        return self._name or "State"


class StatesGroup:
    pass


_storage = {}       # user_id -> state (repr) or None
_data_storage = {}  # user_id -> dict


def _uid(event):
    u = getattr(event, "from_user", None)
    return getattr(u, "id", 1) if u else 1


class FSMContext:
    def __init__(self, uid):
        self.uid = uid

    async def set_state(self, state=None):
        _storage[self.uid] = repr(state) if state is not None else None

    async def get_state(self):
        return _storage.get(self.uid)

    async def update_data(self, **kw):
        _data_storage.setdefault(self.uid, {}).update(kw)

    async def get_data(self):
        return dict(_data_storage.get(self.uid, {}))

    async def clear(self):
        _storage[self.uid] = None
        _data_storage[self.uid] = {}


# ============================ Router / Dispatcher ============================
class _Scope:
    def __init__(self):
        self.handlers = []
        self._filters = []
        self._mws = []

    def __call__(self, *filters):
        def deco(fn):
            self.handlers.append((fn, list(filters)))
            return fn
        return deco

    def filter(self, *filters):
        self._filters.extend(filters)

    def middleware(self, mw):
        self._mws.append(mw)
        return mw

    def outer_middleware(self, mw):
        self._mws.append(mw)
        return mw


class Router:
    def __init__(self, name=None):
        self.name = name
        self.message = _Scope()
        self.callback_query = _Scope()
        self.sub = []

    def include_router(self, r):
        self.sub.append(r)

    def include_routers(self, *rs):
        self.sub.extend(rs)


class Dispatcher(Router):
    last = None

    def __init__(self, *a, **kw):
        super().__init__("dispatcher")
        Dispatcher.last = self

    async def start_polling(self, *a, **kw):
        pass


class BaseMiddleware:
    async def __call__(self, handler, event, data):
        return await handler(event, data)


# ============================ dispatch (simulyatsiya) ============================
async def _match(filters, event):
    for f in filters:
        if isinstance(f, State):
            if _storage.get(_uid(event)) != repr(f):
                return False
            continue
        res = f(event) if callable(f) else bool(f)
        if inspect.isawaitable(res):
            res = await res
        if not res:
            return False
    return True


def _walk(router, kind):
    scope = getattr(router, kind)
    for fn, filters in scope.handlers:
        yield fn, scope._filters + filters
    for sub in router.sub:
        for fn, filters in _walk(sub, kind):
            yield fn, scope._filters + filters


def _wrap_mw(mw, nxt):
    async def inner(event, data):
        return await mw(nxt, event, data)
    return inner


async def _dispatch(event, kind):
    root = Dispatcher.last
    if root is None:
        return None
    root_mws = getattr(root, kind)._mws
    for fn, filters in _walk(root, kind):
        if await _match(filters, event):
            kwargs = {}
            sig = inspect.signature(fn)
            if "state" in sig.parameters:
                kwargs["state"] = FSMContext(_uid(event))

            async def call_handler(ev, data=None):
                return await fn(ev, **kwargs)

            h = call_handler
            for mw in reversed(root_mws):
                h = _wrap_mw(mw, h)
            await h(event, {})
            return fn
    return None


# ============================ harness (checkerlar ishlatadi) ============================
class Rec:
    def __init__(self, event, handler):
        self.event = event
        self.handler = handler

    @property
    def fired(self):
        return self.handler is not None

    def _msg(self):
        return self.event.message if isinstance(self.event, CallbackQuery) else self.event

    def answers(self):
        return [a["text"] for a in self._msg().rec["answers"]]

    def edits(self):
        return [a["text"] for a in self._msg().rec["edits"]]

    def photos(self):
        return self._msg().rec["photos"]

    def sent(self):
        return self.event.bot.sent if self.event.bot else []

    def cb_answered(self):
        return isinstance(self.event, CallbackQuery) and self.event.rec["answered"]

    def last_text(self):
        a = self.answers() + self.edits()
        return a[-1] if a else ""

    def all_text(self):
        return " \n ".join(self.answers() + self.edits())


async def feed(text=None, first_name="User", user_id=1, photo=None, document=None):
    bot = Bot("test")
    ph = [_Photo(photo)] if photo else None
    doc = _Doc(file_id=document) if document else None
    m = Message(text=text, from_user=User(user_id, first_name), photo=ph, document=doc, bot=bot)
    fn = await _dispatch(m, "message")
    return Rec(m, fn)


async def feed_callback(data=None, user_id=1, first_name="User"):
    bot = Bot("test")
    cb = CallbackQuery(data=data, from_user=User(user_id, first_name), bot=bot)
    fn = await _dispatch(cb, "callback_query")
    return Rec(cb, fn)


def state_of(user_id=1):
    return _storage.get(user_id)


def reset():
    Dispatcher.last = None
    _storage.clear()
    _data_storage.clear()
    _sa_store.clear()


# ============================ modullarni sys.modules ga o'rnatish ============================
def _mod(name, **attrs):
    m = _t.ModuleType(name)
    for k, v in attrs.items():
        setattr(m, k, v)
    sys.modules[name] = m
    return m


_mod("aiogram", Bot=Bot, Dispatcher=Dispatcher, Router=Router, F=F, BaseMiddleware=BaseMiddleware)
_mod("aiogram.filters", Command=Command, CommandStart=CommandStart,
     BaseFilter=BaseFilter, StateFilter=StateFilter)
_mod("aiogram.types", Message=Message, CallbackQuery=CallbackQuery, User=User, Chat=Chat,
     KeyboardButton=KeyboardButton, ReplyKeyboardMarkup=ReplyKeyboardMarkup,
     ReplyKeyboardRemove=ReplyKeyboardRemove, InlineKeyboardButton=InlineKeyboardButton,
     InlineKeyboardMarkup=InlineKeyboardMarkup, FSInputFile=FSInputFile,
     BotCommand=BotCommand, ErrorEvent=ErrorEvent)
_mod("aiogram.fsm")
_mod("aiogram.fsm.state", State=State, StatesGroup=StatesGroup)
_mod("aiogram.fsm.context", FSMContext=FSMContext)


# ---- keyboard builder'lar ----
class InlineKeyboardBuilder:
    def __init__(self):
        self._btns = []
        self._adjust = None

    def button(self, text="", callback_data=None, url=None, **kw):
        self._btns.append(InlineKeyboardButton(text=text, callback_data=callback_data, url=url))
        return self

    def add(self, *btns):
        self._btns.extend(btns)
        return self

    def adjust(self, *sizes):
        self._adjust = sizes
        return self

    def as_markup(self, **kw):
        n = (self._adjust or (1,))[0] or 1
        rows = [self._btns[i:i + n] for i in range(0, len(self._btns), n)]
        return InlineKeyboardMarkup(inline_keyboard=rows)


class ReplyKeyboardBuilder:
    def __init__(self):
        self._btns = []
        self._adjust = None

    def button(self, text="", **kw):
        self._btns.append(KeyboardButton(text=text))
        return self

    def adjust(self, *sizes):
        self._adjust = sizes
        return self

    def as_markup(self, **kw):
        n = (self._adjust or (1,))[0] or 1
        rows = [self._btns[i:i + n] for i in range(0, len(self._btns), n)]
        return ReplyKeyboardMarkup(keyboard=rows, **kw)


_mod("aiogram.utils")
_mod("aiogram.utils.keyboard", InlineKeyboardBuilder=InlineKeyboardBuilder,
     ReplyKeyboardBuilder=ReplyKeyboardBuilder)


# ---- soxta dotenv + .env standart qiymatlari (04, 28 darslar) ----
_mod("dotenv", load_dotenv=lambda *a, **k: None)
os.environ.setdefault("BOT_TOKEN", "123456:TEST-TOKEN")
os.environ.setdefault("ADMIN_ID", "42")


# ============================ soxta sqlalchemy (26, 27 darslar) ============================
_sa_store = {}  # Model klass -> instance'lar ro'yxati


class _Col:
    def __init__(self, *a, **kw):
        self.args = a
        self.kw = kw
        self.name = None
        self.model = None

    def __set_name__(self, owner, name):
        self.name = name
        self.model = owner

    def __eq__(self, other):
        return ("eq", self, other)


def mapped_column(*a, **kw):
    return _Col(*a, **kw)


class Mapped:
    def __class_getitem__(cls, item):
        return cls


class BigInteger:
    pass


class String:
    def __init__(self, *a, **k):
        pass


class Integer:
    pass


class _DeclMeta(type):
    pass


class DeclarativeBase(metaclass=_DeclMeta):
    def __init__(self, **kw):
        for k, v in kw.items():
            setattr(self, k, v)


class _Select:
    def __init__(self, what):
        self.what = what
        self._where = []

    def where(self, *conds):
        self._where.extend(conds)
        return self


def select(what):
    return _Select(what)


class _Func:
    def count(self, col=None):
        return ("count", col)


func = _Func()


class _Result:
    def __init__(self, rows):
        self._rows = rows

    def scalar(self):
        return self._rows[0] if self._rows else None

    def scalar_one_or_none(self):
        return self._rows[0] if self._rows else None

    def scalars(self):
        return _Scalars(self._rows)


class _Scalars:
    def __init__(self, rows):
        self._rows = rows

    def all(self):
        return list(self._rows)

    def first(self):
        return self._rows[0] if self._rows else None


def _rows_for(model):
    return list(_sa_store.get(model, []))


def _apply_where(rows, conds):
    out = rows
    for c in conds:
        if isinstance(c, tuple) and c[0] == "eq":
            col, val = c[1], c[2]
            out = [r for r in out if getattr(r, col.name, None) == val]
    return out


class _Session:
    async def __aenter__(self):
        return self

    async def __aexit__(self, *a):
        return False

    def add(self, obj):
        _sa_store.setdefault(type(obj), []).append(obj)

    async def commit(self):
        pass

    async def refresh(self, obj):
        pass

    async def delete(self, obj):
        lst = _sa_store.get(type(obj), [])
        if obj in lst:
            lst.remove(obj)

    async def execute(self, stmt):
        what = stmt.what
        if isinstance(what, tuple) and what[0] == "count":
            col = what[1]
            model = getattr(col, "model", None)
            rows = _apply_where(_rows_for(model), stmt._where) if model else []
            return _Result([len(rows)])
        if isinstance(what, type):
            rows = _apply_where(_rows_for(what), stmt._where)
            return _Result(rows)
        if isinstance(what, _Col):
            rows = _apply_where(_rows_for(what.model), stmt._where)
            return _Result([getattr(r, what.name, None) for r in rows])
        return _Result([])


def create_async_engine(*a, **kw):
    return {"engine": True}


def async_sessionmaker(*a, **kw):
    def factory():
        return _Session()
    return factory


_mod("sqlalchemy", BigInteger=BigInteger, String=String, Integer=Integer, select=select, func=func)
_mod("sqlalchemy.orm", DeclarativeBase=DeclarativeBase, Mapped=Mapped, mapped_column=mapped_column)
_mod("sqlalchemy.ext")
_mod("sqlalchemy.ext.asyncio", create_async_engine=create_async_engine,
     async_sessionmaker=async_sessionmaker)


# test harness moduli
_mod("aiogram_test", feed=feed, feed_callback=feed_callback, reset=reset, state_of=state_of,
     F=F, storage=_storage, data_storage=_data_storage, sa_store=_sa_store)
