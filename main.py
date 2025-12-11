import asyncio
from aiogram import F,Dispatcher,Bot,types
from aiogram.filters import Command
import google.generativeai as genai


gemini_token="AIzaSyAKZUAz1sxtPcRPTu7o99DRPkIrsG7B-jA"
bot_token='8184986573:AAEF1obig_oMgVz4As3HthdKpcCKPBaMY7U'

bot=Bot(bot_token)
dp=Dispatcher()



@dp.message(Command('start'))
async def start(message:types.Message):
    await message.answer('salom savolingizni berishingiz mumkin')



@dp.message()
async def res(message:types.Message):
    send_gift=await message.answer_animation('https://cssbud.com/wp-content/uploads/2022/05/pendulum.gif')
    genai.configure(api_key=gemini_token)

    model = genai.GenerativeModel(
    "gemini-2.5-flash",
    system_instruction=(
        "har doim o'zbek tilida javob ber"
        "muloqot qilishing muloyim va tushunarli bolsin"
    ))
    text=message.text
    response = model.generate_content(f"{text}",)
    await message.answer(f'{response.text}')
    await bot.delete_message(
        chat_id=message.chat.id,
        message_id=send_gift.message_id

    )
    print(response.text)


async def main():
    print('bot ishga tushdi ..')
    await dp.start_polling(bot)

if __name__=='__main__':
    asyncio.run(main())
