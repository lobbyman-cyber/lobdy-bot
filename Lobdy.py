import os
import random
from datetime import date
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

GISTS = [
    "Naija Gist 1: Lagos boy go propose for traffic, ring fall inside gutter. Everybody for bus come down help am find am 😂",
    "Naija Gist 2: One aunty for market sell rice 5k, customer price am 500 naira. Aunty pursue am reach bus stop.",
    "Naija Gist 3: Abuja man buy iPhone 16, na so thief collect am same day, come still ask am for charger.",
    "Naija Gist 4: Student wey no read, go exam hall go write 'God abeg' for all answers. Lecturer give am 2 marks for handwriting.",
    "Naija Gist 5: Boy carry girl go date, order only water. Girl order small chops, pizza, shawarma. Boy fake receive call comot.",
    "Naija Gist 6: For PH, NEPA take light during wedding. Groom use torchlight do vows.",
    "Naija Gist 7: One man trek from Lagos to Ibadan because him girlfriend say 'if you love me, prove am'.",
    "Naija Gist 8: Landlady increase rent, tenant pack load go sleep for church. Pastor come ask am for offering.",
    "Naija Gist 9: Yahoo boy format fail, client send am prayer instead of money.",
    "Naija Gist 10: Girl do makeup 3 hours, rain fall 3 minutes, makeup wash comot. Boy no recognize am again.",
    "Naija Gist 11: Keke rider and LASTMA do race for Lagos. Keke win, LASTMA still catch am.",
    "Naija Gist 12: Man go barbing salon, barb hair, come no get money. Barber barb am again make e balance.",
    "Naija Gist 13: Teacher ask pikin 'wetin be your dream?' Pikin say 'to sleep'. Class burst laugh.",
    "Naija Gist 14: Babe post 'I need urgent 2k' for status. 40 boys reply. Na only one send am.",
    "Naija Gist 15: Man buy suya 10k, dog chop am for road. Man cry, dog still dey look am.",
]

MOTIVATIONS = [
    "If e hard make e hard, I go break am with my guard.",
    "No money today no mean say tomorrow go scatter.",
    "I dey grind for night so my future go shine bright.",
    "Dem say I no fit, watch me turn am to hit.",
    "Pain go come, pain go go, but I go stand and I go grow.",
    "Night fit dark but morning go spark.",
    "What God don write, no man fit wipe.",
    "Small hustle today, big blessing go pay.",
    "Fall today, rise tomorrow, turn your sorrow to power.",
    "Pressure dey squeeze me but e dey make me shine like gem.",
    "I no dey rush my season because my time go align.",
    "Wahala plenty but my head dey empty of quitting.",
    "Tears fit fall tonight but joy go knock tomorrow.",
    "Keep your head up, your season dey follow.",
    "I be original copy, dem no fit clone my story.",
]

RIDDLES = [
    "I dey speak without mouth, I dey hear without ear. I no get body but I dey come alive with wind. Wetin be me? \nAnswer: Echo",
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
    "Wetin be full when you dey eat from am? \nAnswer: Plate",
