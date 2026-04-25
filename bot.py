import time
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters

TOKEN = "YOUR_BOT_TOKEN"

# ---------------- HELP ----------------
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "SyncFlux Bot Commands:\n\n"
        "/sfx – Contract + project overview\n"
        "/airdrop – Airdrop details\n"
        "/presale – Presale information\n"
        "/website – Official website\n"
        "/twitter – Twitter page\n"
        "/youtube – YouTube channel\n"
        "/discord – Discord community\n"
        "/info – Full project overview"
    )

# ---------------- SFX ----------------
async def sfx(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "SyncFlux is a cross-chain DeFi launchpad protocol built on Base. "
        "It enables users to participate in token presales, launch new tokens, earn points, "
        "and qualify for the SFX airdrop — all from a single unified interface.\n\n"
        "Contract Address:\n"
        "0x869B1E476139d48E7232DC04034385bDDfAC269B"
    )

# ---------------- AIRDROP ----------------
async def airdrop(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Airdrop Program\n"
        "30 billion SFX (30% of supply) distributed to eligible wallets. "
        "Maximum 300,000 SFX per wallet. Withdrawable January 1, 2027.\n\n"
        "Qualification Steps:\n"
        "1. Mint Access Pass ($1)\n"
        "2. Claim Username NFT ($2)\n"
        "3. Complete at least one swap\n"
        "4. Refer at least one friend (bonus allocation)"
    )

# ---------------- PRESALE ----------------
async def presale(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "SFX Presale runs up to 90 days or until $100,000 target is reached. "
        "Price starts at $0.005 and increases 1% compounding daily.\n\n"
        "Buying SFX:\n"
        "Select source chain (8 supported)\n"
        "Choose USDC or USDT\n"
        "Enter amount ($1–$10,000)\n"
        "Complete captcha and confirm wallet transaction"
    )

# ---------------- LINKS ----------------
async def website(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("https://syncfluxprotocol.online/")

async def twitter(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("https://x.com/syncfluxprotocol")

async def youtube(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("https://youtube.com/@syncfluxprotocol")

async def discord(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("https://discord.gg/syncflux")

# ---------------- INFO ----------------
async def info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "SyncFlux Protocol is a cross-chain DeFi ecosystem on Base. "
        "It enables presales, swaps, liquidity mining, and token launches across 8 chains.\n\n"
        "Tokenomics:\n"
        "SFX – 50B supply (ecosystem)\n"
        "SFP – 100B supply (rewards)\n\n"
        "Networks: Base, Ethereum, Arbitrum, Optimism, Polygon, BNB Chain, Avalanche, Celo"
    )

# ---------------- WELCOME ----------------
async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    for member in update.message.new_chat_members:
        await update.message.reply_text(
            f"👋 Welcome {member.first_name}!\n"
            "Use /help to explore SyncFlux commands."
        )

# ---------------- GOODBYE ----------------
async def goodbye(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.left_chat_member:
        await update.message.reply_text(
            f"{update.message.left_chat_member.first_name} left the group."
        )

# ---------------- APP SETUP ----------------
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("help", help_command))
app.add_handler(CommandHandler("sfx", sfx))
app.add_handler(CommandHandler("airdrop", airdrop))
app.add_handler(CommandHandler("presale", presale))
app.add_handler(CommandHandler("website", website))
app.add_handler(CommandHandler("twitter", twitter))
app.add_handler(CommandHandler("youtube", youtube))
app.add_handler(CommandHandler("discord", discord))
app.add_handler(CommandHandler("info", info))

app.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome))
app.add_handler(MessageHandler(filters.StatusUpdate.LEFT_CHAT_MEMBER, goodbye))

app.run_polling()
