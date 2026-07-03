import json
import os
from datetime import datetime, timedelta
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

# ==============================================
# ============ ТВОИ ДАННЫЕ =====================
# ==============================================
TOKEN = "8612515341:AAFJGaaaCw99D6OoP-FL1UeGUiTpRulqpB8"
GROUP_ID = -5371846599

# ==============================================
# ============ КАТАЛОГ =========================
# ==============================================
PRODUCTS = [
    {"id": "chiz", "name": "🍰 Чизкейки", "price": "от 1 860 ₽"},
    {"id": "kapk", "name": "🧁 Капкейки", "price": "от 2 370 ₽"},
    {"id": "stakan", "name": "🥤 Торты в стакане", "price": "от 2 185 ₽"},
    {"id": "klub", "name": "🍓 Клубника в шоколаде", "price": "2 490 ₽"},
    {"id": "zefir", "name": "🌸 Зефирные букеты", "price": "от 2 149 ₽"},
    {"id": "nabor_bk", "name": "🎁 Наборы бенто и капкейков", "price": "от 2 670 ₽"},
    {"id": "big", "name": "🎂 Большие торты", "price": "от 3 560 ₽"},
    {"id": "bento", "name": "🍰 Бенто-торты", "price": "от 1 890 ₽"},
    {"id": "flowers", "name": "🌺 Торты с цветами", "price": "от 3 490 ₽"}
]

# ==============================================
# ============ КЛАВИАТУРЫ ======================
# ==============================================

# Главное меню
main_keyboard = [
    [InlineKeyboardButton("📞 Сделать заказ", callback_data="order")],
    [InlineKeyboardButton("🍰 Ассортимент", callback_data="catalog")],
    [InlineKeyboardButton("📅 Сроки заказа", callback_data="terms")],
    [InlineKeyboardButton("ℹ️ О нас", callback_data="about")],
    [InlineKeyboardButton("📞 Контакты", callback_data="contacts")]
]

# Кнопка "Назад"
back_keyboard = [
    [InlineKeyboardButton("◀️ Назад", callback_data="back")]
]

# Кнопка "Сделать заказ"
order_button = [
    [InlineKeyboardButton("📞 Сделать заказ", callback_data="order")]
]

# ==============================================
# ============ СОСТОЯНИЯ ЗАКАЗА ================
# ==============================================
class OrderStates:
    CATEGORY = 'category'
    NAME = 'name'
    DATE = 'date'
    PHONE = 'phone'
    PHOTO = 'photo'

# ==============================================
# ============ ОБРАБОТЧИКИ =====================
# ==============================================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Старт бота"""
    context.user_data.clear()
    
    username = f"@{update.message.from_user.username}" if update.message.from_user.username else "без @"
    
    await update.message.reply_text(
        f"🍰 *Добро пожаловать в нашу кондитерскую!*\n\n"
        f"👤 Ваш логин: {username}\n\n"
        f"✨ Мы готовим десерты с любовью!\n"
        f"Все десерты готовятся только из натуральных ингредиентов.\n\n"
        f"⏱ Срок изготовления ВСЕХ десертов — *от 1 часа*\n\n"
        f"Выберите действие:",
        reply_markup=InlineKeyboardMarkup(main_keyboard),
        parse_mode="Markdown"
    )

# ==============================================
# ============ КНОПКИ ==========================
# ==============================================

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработка всех кнопок"""
    query = update.callback_query
    await query.answer()

    # --- АССОРТИМЕНТ ---
    if query.data == "catalog":
        text = "🍰 *Наш ассортимент:*\n\n"
        for product in PRODUCTS:
            text += f"• {product['name']}\n"
            text += f"  💰 {product['price']}\n"
            text += f"  ⏱ от 1 часа\n\n"
        text += "✨ Все десерты готовим с любовью!"

        keyboard = order_button + back_keyboard

        await query.edit_message_text(
            text,
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode="Markdown"
        )

    # --- СРОКИ ЗАКАЗА ---
    elif query.data == "terms":
        today = datetime.now().date()

        text = "📅 *Сроки изготовления*\n\n"
        text += "⏱ *Срок изготовления ВСЕХ десертов — от 1 часа*\n\n"
        text += "📋 *Наш ассортимент:*\n\n"
        
        for product in PRODUCTS:
            text += f"• {product['name']} — от 1 часа\n"
        
        text += f"\n📆 *Сегодня:* {today.strftime('%d.%m.%Y')}\n"
        text += f"✅ *Минимальный срок:* от 1 часа\n\n"
        text += "🚚 Доставка расчитывается индивидуально \n"
        text += "🏠 Самовывоз — бесплатно"

        keyboard = order_button + back_keyboard

        await query.edit_message_text(
            text,
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode="Markdown"
        )

    # --- О НАС ---
    elif query.data == "about":
        keyboard = order_button + back_keyboard

        await query.edit_message_text(
            "🍰 *О нашей кондитерской*\n\n"
            "✨ Мы — команда профессиональных кондитеров.\n"
            "🌿 Только натуральные ингредиенты.\n"
            "💝 Индивидуальный подход к каждому клиенту.\n"
            "🎉 Более 5000 сладких праздников!\n\n"
            "⏱ Срок изготовления ВСЕХ десертов — *от 1 часа*\n\n"
            "✨ Все десерты готовим с любовью!",
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode="Markdown"
        )

    # --- КОНТАКТЫ ---
    elif query.data == "contacts":
        keyboard = order_button + back_keyboard

        await query.edit_message_text(
            "📞 *Наши контакты*\n\n"
            "📱 *Телефон:* +7 968 472-44-13\n"
            "📧 *Email:* sladosti39@mail.ru\n"
            "📍 *Адрес:* ул. Печатная, д. 26\n\n"
            "⏰ *Время работы:*\n"
            "Пн-Пт: 8:00 - 19:00\n"
            "Сб-Вс: ВЫХОДНОЙ\n\n"
            "✨ Ждем ваших заказов!",
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode="Markdown"
        )

    # --- НАЗАД ---
    elif query.data == "back":
        await query.edit_message_text(
            "🍰 *Главное меню*\n\n"
            "Выберите действие:",
            reply_markup=InlineKeyboardMarkup(main_keyboard),
            parse_mode="Markdown"
        )

    # --- СДЕЛАТЬ ЗАКАЗ (ШАГ 1 - ВЫБОР КАТЕГОРИИ) ---
    elif query.data == "order":
        context.user_data.clear()
        context.user_data['step'] = OrderStates.CATEGORY

        # Создаём кнопки с категориями
        category_buttons = []
        for product in PRODUCTS:
            category_buttons.append([
                InlineKeyboardButton(product['name'], callback_data=f"cat_{product['id']}")
            ])
        category_buttons.append([InlineKeyboardButton("◀️ Назад", callback_data="back")])

        await query.edit_message_text(
            "📝 *Оформление заказа*\n\n"
            "Шаг 1 из 5\n\n"
            "🍰 *Выберите категорию десерта:*",
            reply_markup=InlineKeyboardMarkup(category_buttons),
            parse_mode="Markdown"
        )

    # --- ВЫБОР КАТЕГОРИИ ---
    elif query.data.startswith("cat_"):
        product_id = query.data.replace("cat_", "")
        
        # Находим выбранный товар
        selected_product = None
        for product in PRODUCTS:
            if product['id'] == product_id:
                selected_product = product
                break
        
        if not selected_product:
            await query.edit_message_text("❌ Категория не найдена. Попробуйте снова.")
            return
        
        # Сохраняем выбранную категорию
        context.user_data['category'] = selected_product['name']
        context.user_data['category_id'] = product_id
        context.user_data['step'] = OrderStates.NAME

        await query.edit_message_text(
            f"📝 *Оформление заказа*\n\n"
            f"Шаг 2 из 5\n\n"
            f"✅ *Вы выбрали:* {selected_product['name']}\n\n"
            f"👤 *Как к вам обращаться?*\n"
            f"Напишите ваше имя:",
            parse_mode="Markdown"
        )

# ==============================================
# ============ СООБЩЕНИЯ ОТ КЛИЕНТА ============
# ==============================================

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработка текстовых сообщений от клиента"""
    text = update.message.text
    user = update.message.from_user
    step = context.user_data.get('step')

    # Если не в процессе заказа
    if not step:
        await update.message.reply_text(
            "❓ Используйте кнопки меню или нажмите «Сделать заказ».",
            reply_markup=InlineKeyboardMarkup(main_keyboard)
        )
        return

    # --- ШАГ 2: ИМЯ ---
    if step == OrderStates.NAME:
        if len(text.strip()) < 2:
            await update.message.reply_text("❌ Имя должно содержать хотя бы 2 символа. Попробуйте ещё раз:")
            return

        context.user_data['name'] = text.strip()
        context.user_data['step'] = OrderStates.DATE

        await update.message.reply_text(
            "📝 *Оформление заказа*\n\n"
            "Шаг 3 из 5\n\n"
            "📅 *Дата и время заказа*\n"
            "Напишите дату и время, когда нужен заказ:\n"
            "Например: *20.07.2026 к 14:00*",
            parse_mode="Markdown"
        )

    # --- ШАГ 3: ДАТА ---
    elif step == OrderStates.DATE:
        if len(text.strip()) < 5:
            await update.message.reply_text("❌ Укажите дату в формате: ДД.ММ.ГГГГ к ЧЧ:ММ")
            return

        context.user_data['date'] = text.strip()
        context.user_data['step'] = OrderStates.PHONE

        await update.message.reply_text(
            "📝 *Оформление заказа*\n\n"
            "Шаг 4 из 5\n\n"
            "📞 *Ваш номер телефона*\n"
            "Напишите номер, чтобы мы могли с вами связаться:\n"
            "Например: *+7 999 123-45-67*",
            parse_mode="Markdown"
        )

    # --- ШАГ 4: ТЕЛЕФОН ---
    elif step == OrderStates.PHONE:
        # Убираем пробелы и проверяем длину
        phone = text.strip().replace(' ', '').replace('-', '').replace('(', '').replace(')', '')
        if len(phone) < 10:
            await update.message.reply_text("❌ Номер телефона слишком короткий. Попробуйте ещё раз:")
            return

        context.user_data['phone'] = text.strip()
        context.user_data['step'] = OrderStates.PHOTO

        await update.message.reply_text(
            "📝 *Оформление заказа*\n\n"
            "Шаг 5 из 5\n\n"
            "🖼 *Фото референса*\n"
            "Пришлите фото желаемого десерта (если есть).\n\n"
            "📎 *Если фото нет* — просто напишите «нет»:",
            parse_mode="Markdown"
        )

    # --- ШАГ 5: ФОТО (текстовый пропуск) ---
    elif step == OrderStates.PHOTO:
        if text.lower() in ['нет', 'пропустить', 'skip', 'no', '-']:
            context.user_data['photo'] = None
            await send_order_to_group(update, context)
        else:
            await update.message.reply_text(
                "❌ Пожалуйста, отправьте *фото* или напишите «нет» для пропуска.",
                parse_mode="Markdown"
            )

# ==============================================
# ============ ОБРАБОТКА ФОТО ==================
# ==============================================

async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработка фото от клиента"""
    step = context.user_data.get('step')

    # Если не в процессе заказа
    if not step:
        await update.message.reply_text(
            "❓ Используйте кнопки меню или нажмите «Сделать заказ».",
            reply_markup=InlineKeyboardMarkup(main_keyboard)
        )
        return

    # Если в процессе заказа — сохраняем фото
    if step == OrderStates.PHOTO:
        context.user_data['photo'] = update.message.photo[-1].file_id
        await send_order_to_group(update, context)
    else:
        await update.message.reply_text(
            "📸 Фото получено, но вы ещё не дошли до этого шага.\n"
            "Продолжите заполнение анкеты."
        )

# ==============================================
# ============ ОТПРАВКА ЗАКАЗА В ГРУППУ ========
# ==============================================

async def send_order_to_group(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Отправка готового заказа в группу"""
    user = update.message.from_user
    data = context.user_data

    # Получаем @username
    username = f"@{user.username}" if user.username else "Нет @username"

    # Формируем текст заказа
    order_text = (
        "🎉 *НОВЫЙ ЗАКАЗ!*\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n\n"
        f"🍰 *Категория:* {data.get('category', 'Не указана')}\n"
        f"👤 *Имя:* {data.get('name')}\n"
        f"📅 *Дата и время:* {data.get('date')}\n"
        f"📞 *Телефон:* {data.get('phone')}\n"
        f"🖼 *Фото референса:* {'✅ Есть' if data.get('photo') else '❌ Нет'}\n\n"
        f"━━━━━━━━━━━━━━━━━━━━━━\n"
        f"🆔 ID: {user.id}\n"
        f"👤 {username}\n\n"
        "⏳ *Скоро с вами свяжется наш менеджер для подтверждения!*"
    )

    # Отправляем в группу
    await context.bot.send_message(
        GROUP_ID,
        order_text,
        parse_mode="Markdown"
    )

    # Если есть фото — отправляем отдельно
    if data.get('photo'):
        await context.bot.send_photo(
            GROUP_ID,
            photo=data['photo'],
            caption=f"🖼 *Фото референса от клиента*\n👤 {username}",
            parse_mode="Markdown"
        )

    # Ответ клиенту
    await update.message.reply_text(
        "✅ *Заказ успешно отправлен!*\n\n"
        "Спасибо за доверие! 🥰\n\n"
        "Скоро с вами свяжется наш менеджер для подтверждения.\n\n"
        "📞 Наш телефон: +7 968 472-44-13\n"
        "✉️ Email: sladosti39@mail.ru\n\n"
        "✨ Ждем вас снова!",
        reply_markup=InlineKeyboardMarkup(main_keyboard),
        parse_mode="Markdown"
    )

    # Очищаем данные
    context.user_data.clear()

# ==============================================
# ============ ЗАПУСК ==========================
# ==============================================

def main():
    app = Application.builder().token(TOKEN).build()

    # Команды
    app.add_handler(CommandHandler("start", start))

    # Кнопки
    app.add_handler(CallbackQueryHandler(button_handler))

    # Текстовые сообщения от клиентов
    app.add_handler(MessageHandler(
        filters.TEXT & ~filters.COMMAND & ~filters.Chat(GROUP_ID),
        handle_message
    ))

    # Фото от клиентов
    app.add_handler(MessageHandler(
        filters.PHOTO & ~filters.Chat(GROUP_ID),
        handle_photo
    ))

    print("=" * 50)
    print("🍰 БОТ КОНДИТЕРСКОЙ ЗАПУЩЕН!")
    print(f"📱 ID группы: {GROUP_ID}")
    print("=" * 50)
    print("📋 ЧТО УМЕЕТ БОТ:")
    print("   📞 Сделать заказ (категория, имя, дата, телефон, фото)")
    print("   🍰 Ассортимент с ценами")
    print("   📅 Сроки заказа (от 1 часа)")
    print("   ℹ️ О нас")
    print("   📞 Контакты")
    print("=" * 50)
    print("📨 ЗАКАЗЫ ПРИХОДЯТ В ГРУППУ С @username!")
    print("📞 МЕНЕДЖЕР СВЯЗЫВАЕТСЯ С КЛИЕНТОМ САМ!")
    print("=" * 50)

    app.run_polling()

if __name__ == "__main__":
    main()