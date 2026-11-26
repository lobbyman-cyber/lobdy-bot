import os, random
from datetime import date
from flask import Flask
from threading import Thread
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters

TOKEN = os.environ.get("BOT_TOKEN")

MOTIVATIONS = [
    "If e hard make e hard, I go break am with my guard",
    "No money today no mean say tomorrow go scatter",
    "I dey grind for night so my future go shine bright",
    "Dem say I no fit, watch me turn am to hit",
    "Pain go come, pain go go, but I go stand and I go grow",
    "Night fit dark but morning go spark",
    "What God don write, no man fit wipe",
    "Small hustle today, big blessing go pay",
    "Fall today, rise tomorrow, turn your sorrow to power",
    "Pressure dey squeeze me but e dey make me shine like gem",
    "I no dey rush my season because my time go align",
    "Wahala plenty but my head dey empty of quitting",
    "Tears fit fall tonight but joy go knock tomorrow",
    "Keep your head up, your season dey follow",
    "I be original copy, dem no fit clone my story",
    "Start small, dream big, work hard, no stop",
    "Your delay no be denial, your time dey come",
    "No compare your chapter 1 to another person chapter 20",
    "Every expert once be beginner wey no give up",
    "If you tire, rest, but no quit",
    "Hustle in silence, make success make noise",
    "One day your story go ginger another person",
    "No let fear kill your dream before e start",
    "You don survive 100 percent of your worst days",
    "Small step every day still be progress",
    "God no go bring you this far to leave you",
    "Your future self dey thank you for today hustle",
    "Na who give up lose, na who stand win",
    "Make your pain be fuel, no be prison",
    "Tomorrow go better, just no stop today",
]

RIDDLES = [
    "I dey speak without mouth, I dey hear without ear. Wetin be me? \nAnswer: Echo",
    "Wetin dey always come but never reach? \nAnswer: Tomorrow",
    "I get face but I no dey cry, I get hand but I no dey hold. Wetin be me? \nAnswer: Clock",
    "The more you take from me, the bigger I become. Wetin be me? \nAnswer: Hole",
    "I dey up and down but I no dey move. Wetin be me? \nAnswer: Stairs",
    "Wetin get keys but no fit open door? \nAnswer: Piano",
    "I dey wet when I dey dry person. Wetin be me? \nAnswer: Towel",
    "Wetin you fit catch but you no fit throw? \nAnswer: Cold",
    "I get one eye but I no fit see. Wetin be me? \nAnswer: Needle",
    "Wetin go up but never come down? \nAnswer: Age",
    "I dey run but I no get leg. Wetin be me? \nAnswer: Water",
    "Wetin be full when you dey eat from am? \nAnswer: Pot",
    "I get teeth but I no dey bite. Wetin be me? \nAnswer: Comb",
    "Wetin person wey make am no need am, person wey buy am no use am? \nAnswer: Coffin",
    "I dey inside your house but you no fit touch me. Wetin be me? \nAnswer: Shadow",
    "I get neck but no head. Wetin be me? \nAnswer: Bottle",
    "Wetin get many holes but e fit hold water? \nAnswer: Sponge",
    "I dey always in front of you but you no fit see me. Wetin be me? \nAnswer: Future",
    "Wetin you go break before you use am? \nAnswer: Egg",
    "I get city but no house, I get river but no water. Wetin be me? \nAnswer: Map",
    "Wetin dey go round house but e no dey move? \nAnswer: Fence",
    "I be tall when I be young, I be short when I be old. Wetin be me? \nAnswer: Candle",
    "Wetin get head and tail but no body? \nAnswer: Coin",
    "The more of me, the less you see. Wetin be me? \nAnswer: Darkness",
    "I dey fly without wings, I dey cry without eyes. Wetin be me? \nAnswer: Cloud",
    "Wetin you fit keep after you give am to another person? \nAnswer: Your word",
    "I get legs but I no fit walk. Wetin be me? \nAnswer: Table",
    "Wetin dey come once in a minute, twice in a moment, but never in a thousand years? \nAnswer: Letter M",
    "I dey white when I dirty, I dey black when I clean. Wetin be me? \nAnswer: Blackboard",
    "Wetin get one leg and e no fit stand alone? \nAnswer: Umbrella",
]

JOKES = [
    "Why NEPA no get girlfriend? Because e dey always disappoint",
    "Lagos traffic be like relationship, you go dey inside, you no know when e go end",
    "My village people follow me reach Lagos, dem even pay transport",
    "Nigerian mother: I go count 1 to 3 - Na so 3 be like death sentence",
    "If you never chop beating for not eating food wey you no like, you never be Naija pikin",
    "Fuel price don high reach where keke rider dey use bicycle do delivery",
    "My phone battery low pass my hope for NEPA",
    "Naija exam: You read chapter 1-5, exam come from chapter 10 wey teacher no teach",
    "Why did the chicken cross the road in Lagos? To dodge LASTMA",
    "My account balance dey always do hide and seek",
    "Aunty for market: Last price 5k - 2 mins later: Oya bring 500",
    "If you hear calm down for Naija, wahala don already start",
    "My landlord na part-time motivational speaker, full-time rent increaser",
    "Naija parents: I no be your mate - but dem go still ask you for WiFi password",
    "I tell my crush I like you, she reply seen. My heart don go on leave",
    "For Naija, I dey come mean say e never even bath",
    "NEPA bring light, everybody shout Up NEPA like say dem win World Cup",
    "My mama beat me, come still ask me why I dey cry",
    "Naija police: Oga, anything for the boys? - Boys don turn tax",
    "I buy shoe 30k, rain carry one leg go. I dey wear one leg since",
    "Teacher: Who no do assignment? Whole class: Na network",
    "For Naija, generator sound na lullaby",
    "My babe say she dey busy, but she dey online dey post meme",
    "If you never use torchlight take find phone wey dey your hand, you no be Naija pikin",
    "Uncle wey no send you money for Christmas go ask you you don grow o",
    "I go market with 10k, I come back with nylon and regret",
    "Naija wedding: You go chop rice, dem go still give you takeaway",
    "My data finish for middle of argument, I lose the fight",
    "For Lagos, if you miss bus, you don miss your destiny",
    "I tell God give me money, God give me idea. I still dey wait for money",
]

MEMES = [
    "When NEPA bring light and you don already sleep",
    "Me when I check my account after weekend - Who chop my money? Na me",
    "When teacher say bring your parent tomorrow - My leg don dey shake",
    "Lagos driver: I go enter small gap - The gap na for ant",
    "When you send good morning by 2pm, na still morning for my side",
    "Me pretending to work when boss dey pass - Alt + Tab champion",
    "When mama say I get something to tell you - My soul don leave body",
    "Nigerian student after exam: I go pass - Result: Come and carry your 12/100",
    "When you cook rice and water finish before rice done - Survival mode on",
    "My face when somebody say send me your account number, I go send you 100k",
    "When data finish for middle of gist - Na war",
    "Me when I hear free food - I don already dey there before dem call me",
    "When your crush view your status but no reply - Pain",
    "PHCN: Light go come 2am. Me: I go wait like vigilante",
    "When you trek reach house and NEPA take light - Na to cry",
    "Me when I see typing for 5 minutes, then e send ok",
    "When you wear white go party and somebody pour red wine",
    "My face when landlord knock by 6am for rent",
    "When you chop last meat for pot and mama dey look you",
    "Me when I hear we need to talk - I don die already",
    "When you snap fine picture and network no gree upload am",
    "Me after I say last time for the 10th time",
    "When your phone fall and screen no break - Miracle",
    "Me when I see my ex with new person - I dey smile but I dey cry inside",
    "When you cook and food sweet pass your mama own - Pride",
    "Me when I hear free WiFi - I don connect before dem finish talk",
    "When you go market with list, you come back with wetin no dey list",
    "My face when I remember say tomorrow na Monday",
    "When you dey form busy but you dey play game",
    "Me when I hear Lobdy don drop new gist - I don run come",
]

NEWS = [
    "Fuel price still dey hot topic for Naija today",
    "Super Eagles prepare for next big match",
    "Lagos traffic: New road work start today, carry patience",
    "Dollar to Naira update dey shake market",
    "New student loan update don drop",
    "Afrobeats artists dey top world chart again",
    "Rain go fall for Lagos and PH today, carry umbrella",
    "Big Brother Naija gist still dey trend",
    "New phone launch for Naija market",
    "NEPA promise better light this week, we dey watch",
    "Nollywood film don enter Netflix top 10",
    "ASUU and FG still dey talk, students dey hope",
    "Lagos to Ibadan train add new time",
    "Food price for market still dey go up small",
    "Nigerian chef break record again for cooking",
    "New airport road for Abuja don open",
    "Youth empowerment program don start for Delta",
    "Warri market women complain about price of garri",
    "Nigerian music star win award for abroad",
    "Fuel scarcity rumour: Government say no wahala",
    "New school resumption date don drop",
    "Police warn against fake news for WhatsApp",
    "Nigerian footballer score hat-trick for Europe",
    "Tech boys for Lagos build new app wey dey trend",
    "Health workers warn about malaria this season",
    "Lagos beach party go hold this weekend",
    "New minimum wage talk still dey go on",
    "Nigerian comedy show sell out for London",
    "Road safety warn drivers for festive season",
    "Lobdy Bot don reach 1000 users, thank you all",
]

user_progress = {}

def get_next(pool, user_id, name):
    today = str(date.today())
    if user_id not in user_progress or user_progress[user_id].get("date") != today:
        user_progress[user_id] = {"date": today, "motivation": [], "riddle": [], "joke": [], "meme": [], "news": []}
    seen = user_progress[user_id][name]
    remaining = [i for i in range(len(pool)) if i not in seen]
    if not remaining:
        return None
    random.seed(date.today().toordinal() + user_id + len(seen))
    idx = random.choice(remaining)
    seen.append(idx)
    return pool[idx]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Welcome to Lobdy! \n\n/motivation - Daily Ginger\n/riddle - Riddle\n/joke - Naija Joke\n/meme - Meme\n/news - Daily News\n\nTap again for next one. When you finish today 30, come back tomorrow!")

async def make_handler(pool, name, done_msg):
    async def handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
        item = get_next(pool, update.effective_user.id, name)
        if item is None:
            await update.message.reply_text(done_msg)
        else:
            await update.message.reply_text(item)
    return handler

async def hi(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hi! How you dey? Try /motivation, /riddle, /joke, /meme, /news")

app_flask = Flask(__name__)
@app_flask.route("/")
def home():
    return "Lobdy is alive!"

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app_flask.run(host="0.0.0.0", port=port)

if __name__ == "__main__":
    Thread(target=run_flask).start()
    app_bot = ApplicationBuilder().token(TOKEN).build()
    app_bot.add_handler(CommandHandler("start", start))
    app_bot.add_handler(CommandHandler("motivation", make_handler(MOTIVATIONS, "motivation", "You don finish today motivation o! Come back tomorrow")))
    app_bot.add_handler(CommandHandler("riddle", make_handler(RIDDLES, "riddle", "You don finish today riddles o! Come back tomorrow")))
    app_bot.add_handler(CommandHandler("joke", make_handler(JOKES, "joke", "You don finish today jokes o! Come back tomorrow")))
    app_bot.add_handler(CommandHandler("meme", make_handler(MEMES, "meme", "You don finish today memes o! Come back tomorrow")))
    app_bot.add_handler(CommandHandler("news", make_handler(NEWS, "news", "You don finish today news o! Come back tomorrow")))
    app_bot.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, hi))
    app_bot.run_polling()
