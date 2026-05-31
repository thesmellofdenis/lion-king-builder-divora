import json

DEFAULT_SLIDES = [
    {
        "id": "slide-1",
        "title": "Title Slide",
        "icon": "🦁",
        "background": "#0D1B2A",
        "elements": [
            {
                "id": "el-1-1",
                "type": "text",
                "content": "🦁 The Lion King: Safari English Adventure! 🦁",
                "x": 8, "y": 8, "width": 84, "height": 14,
                "fontSize": 40, "color": "#FFB347", "bold": True, "alignment": "center",
                "fontFamily": "Fredoka One"
            },
            {
                "id": "el-1-2",
                "type": "shape",
                "shapeType": "rect",
                "x": 30, "y": 25, "width": 40, "height": 0.5,
                "backgroundColor": "#FF6B35", "borderRadius": 4
            },
            {
                "id": "el-1-3",
                "type": "text",
                "content": "Fun Videos, Songs & Games for Kids!",
                "x": 10, "y": 28, "width": 80, "height": 10,
                "fontSize": 24, "color": "#FFF8DC", "bold": False, "alignment": "center",
                "fontFamily": "Open Sans"
            },
            {
                "id": "el-1-4",
                "type": "card",
                "content": "📖 Level: Kids 8-12",
                "x": 10, "y": 45, "width": 24, "height": 10,
                "fontSize": 16, "color": "#FFF8DC", "bold": True, "alignment": "center",
                "backgroundColor": "#1A1A5E", "borderColor": "#FFB347"
            },
            {
                "id": "el-1-5",
                "type": "card",
                "content": "🎯 Focus: Listening & Speaking",
                "x": 38, "y": 45, "width": 24, "height": 10,
                "fontSize": 16, "color": "#FFF8DC", "bold": True, "alignment": "center",
                "backgroundColor": "#1A1A5E", "borderColor": "#FFB347"
            },
            {
                "id": "el-1-6",
                "type": "card",
                "content": "📝 Vocabulary & Tenses",
                "x": 66, "y": 45, "width": 24, "height": 10,
                "fontSize": 16, "color": "#FFF8DC", "bold": True, "alignment": "center",
                "backgroundColor": "#1A1A5E", "borderColor": "#FFB347"
            },
            {
                "id": "el-1-7",
                "type": "text",
                "content": "Teacher: [Your Name] 👑",
                "x": 20, "y": 70, "width": 60, "height": 10,
                "fontSize": 20, "color": "#8B4513", "bold": True, "alignment": "center",
                "fontFamily": "Fredoka One"
            },
            {
                "id": "el-1-8",
                "type": "text",
                "content": "🌅 Cute cartoon lion cub on Pride Rock, bright savanna sunset",
                "x": 10, "y": 82, "width": 80, "height": 8,
                "fontSize": 12, "color": "#FFB34780", "bold": False, "alignment": "center",
                "fontFamily": "Open Sans", "italic": True
            }
        ]
    },
    {
        "id": "slide-2",
        "title": "Warm-up",
        "icon": "🗣️",
        "background": "#FFF0A0",
        "elements": [
            {
                "id": "el-2-1",
                "type": "text",
                "content": "🗣️ Hello, Safari Friends!",
                "x": 5, "y": 5, "width": 90, "height": 14,
                "fontSize": 38, "color": "#8B4513", "bold": True, "alignment": "center",
                "fontFamily": "Fredoka One"
            },
            {
                "id": "el-2-2",
                "type": "card",
                "content": "🎬 Have you watched \"The Lion King\"?\nWhat do you remember?",
                "x": 5, "y": 25, "width": 28, "height": 30,
                "fontSize": 16, "color": "#2C1804", "bold": False, "alignment": "center",
                "backgroundColor": "#FFFFFF", "borderColor": "#FF6B35",
                "icon": "🎬"
            },
            {
                "id": "el-2-3",
                "type": "card",
                "content": "🦁 Which character do you like\nthe most and why?",
                "x": 36, "y": 25, "width": 28, "height": 30,
                "fontSize": 16, "color": "#2C1804", "bold": False, "alignment": "center",
                "backgroundColor": "#FFFFFF", "borderColor": "#FF6B35",
                "icon": "🦁"
            },
            {
                "id": "el-2-4",
                "type": "card",
                "content": "🌍 What is the main message\nof the movie?",
                "x": 67, "y": 25, "width": 28, "height": 30,
                "fontSize": 16, "color": "#2C1804", "bold": False, "alignment": "center",
                "backgroundColor": "#FFFFFF", "borderColor": "#FF6B35",
                "icon": "🌍"
            },
            {
                "id": "el-2-5",
                "type": "text",
                "content": "🎤 Say \"Hello\" in the chat!",
                "x": 20, "y": 65, "width": 60, "height": 12,
                "fontSize": 24, "color": "#E54B1B", "bold": True, "alignment": "center",
                "fontFamily": "Fredoka One"
            },
            {
                "id": "el-2-6",
                "type": "text",
                "content": "🐾🐾🐾",
                "x": 30, "y": 82, "width": 40, "height": 10,
                "fontSize": 28, "color": "#8B4513", "bold": False, "alignment": "center",
                "fontFamily": "Open Sans"
            }
        ]
    },
    {
        "id": "slide-3",
        "title": "Video 1 — Story",
        "icon": "🎬",
        "background": "#FFF3E0",
        "elements": [
            {
                "id": "el-3-1",
                "type": "text",
                "content": "🎬 Video Part 1 — The Trailer",
                "x": 5, "y": 3, "width": 90, "height": 10,
                "fontSize": 32, "color": "#E54B1B", "bold": True, "alignment": "center",
                "fontFamily": "Fredoka One"
            },
            {
                "id": "el-3-2",
                "type": "card",
                "content": "🔗 Watch: The Lion King Trailer\nhttps://en.islcollective.com/.../605548",
                "x": 5, "y": 15, "width": 90, "height": 10,
                "fontSize": 14, "color": "#1A1A5E", "bold": True, "alignment": "center",
                "backgroundColor": "#E3F2FD", "borderColor": "#87CEEB"
            },
            {
                "id": "el-3-3",
                "type": "text",
                "content": "📚 Vocabulary",
                "x": 3, "y": 28, "width": 44, "height": 8,
                "fontSize": 22, "color": "#E54B1B", "bold": True, "alignment": "left",
                "fontFamily": "Fredoka One"
            },
            {
                "id": "el-3-4",
                "type": "card",
                "content": "• Heir (n) — Наследник\n• Tragedy (n) — Трагедия\n• Exile (n/v) — Изгнание\n• Fate (n) — Судьба",
                "x": 3, "y": 36, "width": 44, "height": 36,
                "fontSize": 15, "color": "#2C1804", "bold": False, "alignment": "left",
                "backgroundColor": "#FFFFFF", "borderColor": "#FF6B35"
            },
            {
                "id": "el-3-5",
                "type": "text",
                "content": "🗣️ Speaking Questions",
                "x": 52, "y": 28, "width": 46, "height": 8,
                "fontSize": 22, "color": "#E54B1B", "bold": True, "alignment": "left",
                "fontFamily": "Fredoka One"
            },
            {
                "id": "el-3-6",
                "type": "card",
                "content": "1. Did you see the stampede? 🦬\n2. Who is the bad lion? 😈\n3. What is the Circle of Life? 🌍\n4. Would you be a King? 👑\n5. Draw a face! 😱😮😊",
                "x": 52, "y": 36, "width": 46, "height": 36,
                "fontSize": 15, "color": "#2C1804", "bold": False, "alignment": "left",
                "backgroundColor": "#FFFFFF", "borderColor": "#FF6B35"
            }
        ]
    },
    {
        "id": "slide-4",
        "title": "Video 2 — Song",
        "icon": "🎵",
        "background": "#E8F5E9",
        "elements": [
            {
                "id": "el-4-1",
                "type": "text",
                "content": "🎵 Video Part 2 — Hakuna Matata!",
                "x": 5, "y": 3, "width": 90, "height": 10,
                "fontSize": 32, "color": "#2E7D32", "bold": True, "alignment": "center",
                "fontFamily": "Fredoka One"
            },
            {
                "id": "el-4-2",
                "type": "card",
                "content": "🔗 Watch: Hakuna Matata Song\nhttps://en.islcollective.com/.../241554",
                "x": 5, "y": 15, "width": 90, "height": 10,
                "fontSize": 14, "color": "#1B5E20", "bold": True, "alignment": "center",
                "backgroundColor": "#A5D6A7", "borderColor": "#2E7D32"
            },
            {
                "id": "el-4-3",
                "type": "text",
                "content": "📚 Vocabulary",
                "x": 3, "y": 28, "width": 44, "height": 8,
                "fontSize": 22, "color": "#2E7D32", "bold": True, "alignment": "left",
                "fontFamily": "Fredoka One"
            },
            {
                "id": "el-4-4",
                "type": "card",
                "content": "• Problem (n) — Проблема\n• Worry (n/v) — Беспокойство\n• Hakuna Matata — Нет проблем!\n• Carefree (adj) — Беспечный",
                "x": 3, "y": 36, "width": 44, "height": 36,
                "fontSize": 15, "color": "#2C1804", "bold": False, "alignment": "left",
                "backgroundColor": "#FFFFFF", "borderColor": "#2E7D32"
            },
            {
                "id": "el-4-5",
                "type": "text",
                "content": "🗣️ Speaking Questions",
                "x": 52, "y": 28, "width": 46, "height": 8,
                "fontSize": 22, "color": "#2E7D32", "bold": True, "alignment": "left",
                "fontFamily": "Fredoka One"
            },
            {
                "id": "el-4-6",
                "type": "card",
                "content": "1. Sing with Timon! 🎤\n2. What does Hakuna Matata mean? 🤔\n3. Do you worry a lot? 😰\n4. Would you live like Timon? 🦗\n5. Show your dance move! 💃🕺",
                "x": 52, "y": 36, "width": 46, "height": 36,
                "fontSize": 15, "color": "#2C1804", "bold": False, "alignment": "left",
                "backgroundColor": "#FFFFFF", "borderColor": "#2E7D32"
            }
        ]
    },
    {
        "id": "slide-5",
        "title": "Grammar",
        "icon": "📝",
        "background": "#E3F2FD",
        "elements": [
            {
                "id": "el-5-1",
                "type": "text",
                "content": "📝 Time Travel: Simple vs. Continuous",
                "x": 5, "y": 3, "width": 90, "height": 10,
                "fontSize": 32, "color": "#1A1A5E", "bold": True, "alignment": "center",
                "fontFamily": "Fredoka One"
            },
            {
                "id": "el-5-2",
                "type": "card",
                "content": "🟠 Present Simple\nEvery day / Always\n\n✅ Simba lives with his dad.\n✅ The sun rises every morning.\n✅ Lions always hunt at night.\n\n⏰ always • usually • every day",
                "x": 3, "y": 16, "width": 44, "height": 56,
                "fontSize": 16, "color": "#2C1804", "bold": False, "alignment": "center",
                "backgroundColor": "#FFFFFF", "borderColor": "#FF6B35"
            },
            {
                "id": "el-5-3",
                "type": "card",
                "content": "🔵 Present Continuous\nRight Now / At the moment\n\n✅ Simba is running now.\n✅ Mufasa is teaching him.\n✅ Look! The wildebeests are running!\n\n⏰ now • at the moment • look!",
                "x": 53, "y": 16, "width": 44, "height": 56,
                "fontSize": 16, "color": "#2C1804", "bold": False, "alignment": "center",
                "backgroundColor": "#FFFFFF", "borderColor": "#87CEEB"
            },
            {
                "id": "el-5-4",
                "type": "text",
                "content": "⚡ VS ⚡",
                "x": 42, "y": 35, "width": 16, "height": 12,
                "fontSize": 26, "color": "#FFB347", "bold": True, "alignment": "center",
                "fontFamily": "Fredoka One"
            },
            {
                "id": "el-5-5",
                "type": "text",
                "content": "🚂 Simple = Slow train (every day)  |  🚀 Continuous = Rocket (NOW!)",
                "x": 5, "y": 78, "width": 90, "height": 10,
                "fontSize": 16, "color": "#1A1A5E", "bold": True, "alignment": "center",
                "fontFamily": "Open Sans"
            }
        ]
    },
    {
        "id": "slide-6",
        "title": "Video 3 — Dialog",
        "icon": "🎬",
        "background": "#F3E5F5",
        "elements": [
            {
                "id": "el-6-1",
                "type": "text",
                "content": "🎬 Video Part 3 — Simba & Mufasa Talk",
                "x": 5, "y": 3, "width": 90, "height": 10,
                "fontSize": 30, "color": "#5C2D0A", "bold": True, "alignment": "center",
                "fontFamily": "Fredoka One"
            },
            {
                "id": "el-6-2",
                "type": "card",
                "content": "🔗 Watch: Present Simple vs Continuous\nhttps://en.islcollective.com/.../1262012",
                "x": 5, "y": 15, "width": 90, "height": 10,
                "fontSize": 14, "color": "#1A1A5E", "bold": True, "alignment": "center",
                "backgroundColor": "#E3F2FD", "borderColor": "#5C2D0A"
            },
            {
                "id": "el-6-3",
                "type": "text",
                "content": "📚 Vocabulary",
                "x": 3, "y": 28, "width": 44, "height": 8,
                "fontSize": 22, "color": "#5C2D0A", "bold": True, "alignment": "left",
                "fontFamily": "Fredoka One"
            },
            {
                "id": "el-6-4",
                "type": "card",
                "content": "• Rule (n) — Правило\n• Danger (n) — Опасность\n• King (n) — Король\n• Respect (n/v) — Уважение",
                "x": 3, "y": 36, "width": 44, "height": 36,
                "fontSize": 15, "color": "#2C1804", "bold": False, "alignment": "left",
                "backgroundColor": "#FFFFFF", "borderColor": "#5C2D0A"
            },
            {
                "id": "el-6-5",
                "type": "text",
                "content": "🗣️ Speaking Questions",
                "x": 52, "y": 28, "width": 46, "height": 8,
                "fontSize": 22, "color": "#5C2D0A", "bold": True, "alignment": "left",
                "fontFamily": "Fredoka One"
            },
            {
                "id": "el-6-6",
                "type": "card",
                "content": "1. Now or every day? Listen! 👂\n2. Find the word \"danger\"! ⚠️\n3. Say: \"I am learning...\" 📖\n4. What are your school rules? 🏫\n5. Who is the leader in your family? 👨‍👩‍👧",
                "x": 52, "y": 36, "width": 46, "height": 36,
                "fontSize": 15, "color": "#2C1804", "bold": False, "alignment": "left",
                "backgroundColor": "#FFFFFF", "borderColor": "#5C2D0A"
            }
        ]
    },
    {
        "id": "slide-7",
        "title": "Gap Fill",
        "icon": "✏️",
        "background": "#FFF8DC",
        "elements": [
            {
                "id": "el-7-1",
                "type": "text",
                "content": "✏️ Fill in the Blanks!",
                "x": 5, "y": 3, "width": 90, "height": 12,
                "fontSize": 36, "color": "#8B4513", "bold": True, "alignment": "center",
                "fontFamily": "Fredoka One"
            },
            {
                "id": "el-7-2",
                "type": "text",
                "content": "Choose: Present Simple or Present Continuous",
                "x": 10, "y": 14, "width": 80, "height": 6,
                "fontSize": 18, "color": "#6D4C41", "bold": False, "alignment": "center",
                "fontFamily": "Open Sans"
            },
            {
                "id": "el-7-3",
                "type": "card",
                "content": "1️⃣  Simba usually ________ (play) with Nala,\n      but today he ________ (sit) in the cave.",
                "x": 5, "y": 24, "width": 90, "height": 16,
                "fontSize": 18, "color": "#2C1804", "bold": False, "alignment": "left",
                "backgroundColor": "#FFFFFF", "borderColor": "#FFB347"
            },
            {
                "id": "el-7-4",
                "type": "card",
                "content": "2️⃣  Look! Mufasa ________ (teach) Simba\n      about the Kingdom right now.",
                "x": 5, "y": 43, "width": 90, "height": 16,
                "fontSize": 18, "color": "#2C1804", "bold": False, "alignment": "left",
                "backgroundColor": "#FFFFFF", "borderColor": "#FFB347"
            },
            {
                "id": "el-7-5",
                "type": "card",
                "content": "3️⃣  The sun ________ (rise) every morning,\n      and now it ________ (shine) brightly.",
                "x": 5, "y": 62, "width": 90, "height": 16,
                "fontSize": 18, "color": "#2C1804", "bold": False, "alignment": "left",
                "backgroundColor": "#FFFFFF", "borderColor": "#FFB347"
            },
            {
                "id": "el-7-6",
                "type": "text",
                "content": "💡 Tip: always, every day → Simple  |  now, look → Continuous",
                "x": 5, "y": 84, "width": 90, "height": 8,
                "fontSize": 14, "color": "#8B4513", "bold": True, "alignment": "center",
                "fontFamily": "Open Sans"
            }
        ]
    },
    {
        "id": "slide-8",
        "title": "Debate",
        "icon": "⚖️",
        "background": "#0D1B2A",
        "elements": [
            {
                "id": "el-8-1",
                "type": "text",
                "content": "⚖️ Hakuna Matata vs. King!",
                "x": 5, "y": 3, "width": 90, "height": 12,
                "fontSize": 36, "color": "#FFB347", "bold": True, "alignment": "center",
                "fontFamily": "Fredoka One"
            },
            {
                "id": "el-8-2",
                "type": "text",
                "content": "🤔 Is it better to be free or to be a leader?",
                "x": 10, "y": 16, "width": 80, "height": 8,
                "fontSize": 20, "color": "#FFF8DC", "bold": False, "alignment": "center",
                "fontFamily": "Open Sans"
            },
            {
                "id": "el-8-3",
                "type": "card",
                "content": "🟢 Team Fun (Timon & Pumbaa)\n\n🌴 No stress, no worries\n🎵 Freedom to enjoy life\n🦗 Simple pleasures (bugs!)\n😊 Mental health matters\n\n\"Hakuna Matata!\"",
                "x": 3, "y": 28, "width": 44, "height": 52,
                "fontSize": 16, "color": "#2C1804", "bold": False, "alignment": "center",
                "backgroundColor": "#FFFFFF", "borderColor": "#2E7D32"
            },
            {
                "id": "el-8-4",
                "type": "card",
                "content": "🟠 Team King (Mufasa & Simba)\n\n👑 Leaders protect their people\n🌍 Circle of Life needs balance\n💪 Facing problems = strength\n🦁 \"Remember who you are!\"\n\n\"Take your place!\"",
                "x": 53, "y": 28, "width": 44, "height": 52,
                "fontSize": 16, "color": "#2C1804", "bold": False, "alignment": "center",
                "backgroundColor": "#FFFFFF", "borderColor": "#E54B1B"
            },
            {
                "id": "el-8-5",
                "type": "text",
                "content": "⚡ VS ⚡",
                "x": 42, "y": 45, "width": 16, "height": 10,
                "fontSize": 24, "color": "#FFB347", "bold": True, "alignment": "center",
                "fontFamily": "Fredoka One"
            }
        ]
    },
    {
        "id": "slide-9",
        "title": "Writing",
        "icon": "✍️",
        "background": "#FFF0C0",
        "elements": [
            {
                "id": "el-9-1",
                "type": "text",
                "content": "✍️ Simba's Diary",
                "x": 5, "y": 3, "width": 90, "height": 12,
                "fontSize": 36, "color": "#6D4C41", "bold": True, "alignment": "center",
                "fontFamily": "Fredoka One"
            },
            {
                "id": "el-9-2",
                "type": "text",
                "content": "You are Simba! Write a diary (100-120 words).",
                "x": 10, "y": 16, "width": 80, "height": 8,
                "fontSize": 18, "color": "#5C2D0A", "bold": False, "alignment": "center",
                "fontFamily": "Open Sans"
            },
            {
                "id": "el-9-3",
                "type": "card",
                "content": "💚 What do you feel?\n(Freedom? Boredom? Missing dad?)\n\n📅 How do you spend your day?\n(Simple for routine, Continuous for now)\n\n🏠 What about returning home?",
                "x": 3, "y": 26, "width": 55, "height": 44,
                "fontSize": 16, "color": "#2C1804", "bold": False, "alignment": "left",
                "backgroundColor": "#FFFFFF", "borderColor": "#FF6B35"
            },
            {
                "id": "el-9-4",
                "type": "card",
                "content": "📌 Must-use words:\n\n🟠 heir\n🟠 exile\n🟠 burden\n🟠 worry",
                "x": 62, "y": 26, "width": 35, "height": 44,
                "fontSize": 16, "color": "#2C1804", "bold": False, "alignment": "center",
                "backgroundColor": "#FFF3E0", "borderColor": "#FF6B35"
            },
            {
                "id": "el-9-5",
                "type": "card",
                "content": "📖 Dear Diary,\n\nToday I am sitting under a big tree...\nI usually eat bugs with Timon...\nBut sometimes I worry about...\n\n[Write here!]",
                "x": 3, "y": 74, "width": 94, "height": 22,
                "fontSize": 14, "color": "#6D4C41", "bold": False, "alignment": "left",
                "backgroundColor": "#FFF8DC", "borderColor": "#8B4513"
            }
        ]
    },
    {
        "id": "slide-10",
        "title": "Describe Picture",
        "icon": "🖼️",
        "background": "#FFF3E0",
        "elements": [
            {
                "id": "el-10-1",
                "type": "text",
                "content": "🖼️ What's Happening?",
                "x": 5, "y": 3, "width": 90, "height": 12,
                "fontSize": 36, "color": "#E54B1B", "bold": True, "alignment": "center",
                "fontFamily": "Fredoka One"
            },
            {
                "id": "el-10-2",
                "type": "card",
                "content": "🌅\n\nSimba, Timon & Pumbaa\nwatching the sunrise\n\n[Insert image from Canva]",
                "x": 3, "y": 18, "width": 50, "height": 68,
                "fontSize": 18, "color": "#5C2D0A", "bold": False, "alignment": "center",
                "backgroundColor": "#FFDD80", "borderColor": "#E89B2D"
            },
            {
                "id": "el-10-3",
                "type": "text",
                "content": "🗣️ Answer these:",
                "x": 56, "y": 18, "width": 42, "height": 8,
                "fontSize": 22, "color": "#E54B1B", "bold": True, "alignment": "left",
                "fontFamily": "Fredoka One"
            },
            {
                "id": "el-10-4",
                "type": "card",
                "content": "🔵 What are they doing?\n   (Present Continuous)\n\n🟠 What are their habits?\n   (Present Simple)\n\n😊 Are they happy? Why?\n\n🎨 Title this picture!\n\n📖 BONUS: What happens next?",
                "x": 56, "y": 28, "width": 42, "height": 58,
                "fontSize": 15, "color": "#2C1804", "bold": False, "alignment": "left",
                "backgroundColor": "#FFFFFF", "borderColor": "#FFB347"
            }
        ]
    },
    {
        "id": "slide-11",
        "title": "Free Talk",
        "icon": "💬",
        "background": "#F3E5F5",
        "elements": [
            {
                "id": "el-11-1",
                "type": "text",
                "content": "💬 Tell Me About YOU!",
                "x": 5, "y": 3, "width": 90, "height": 12,
                "fontSize": 36, "color": "#7B1FA2", "bold": True, "alignment": "center",
                "fontFamily": "Fredoka One"
            },
            {
                "id": "el-11-2",
                "type": "card",
                "content": "🦁 Be a Lion!\n\nWhen did you have to be brave\ninstead of living \"Hakuna Matata\"?\nWhat happened?",
                "x": 3, "y": 18, "width": 30, "height": 34,
                "fontSize": 15, "color": "#2C1804", "bold": False, "alignment": "center",
                "backgroundColor": "#FFF3E0", "borderColor": "#FF6B35"
            },
            {
                "id": "el-11-3",
                "type": "card",
                "content": "👑 Your Character\n\nWho would you be?\nKing or carefree bug-eater?",
                "x": 35, "y": 18, "width": 30, "height": 34,
                "fontSize": 15, "color": "#2C1804", "bold": False, "alignment": "center",
                "backgroundColor": "#E3F2FD", "borderColor": "#87CEEB"
            },
            {
                "id": "el-11-4",
                "type": "card",
                "content": "📖 Life Lesson\n\nWhat lesson from the movie\ndo you use in your life?",
                "x": 67, "y": 18, "width": 30, "height": 34,
                "fontSize": 15, "color": "#2C1804", "bold": False, "alignment": "center",
                "backgroundColor": "#E8F5E9", "borderColor": "#2E7D32"
            },
            {
                "id": "el-11-5",
                "type": "card",
                "content": "🔮 Remember Who You Are\n\nWho are YOU? What makes you special?",
                "x": 10, "y": 56, "width": 38, "height": 28,
                "fontSize": 15, "color": "#2C1804", "bold": False, "alignment": "center",
                "backgroundColor": "#FCE4EC", "borderColor": "#FF4500"
            },
            {
                "id": "el-11-6",
                "type": "card",
                "content": "✨ Create a Character!\n\nName? Habit (Simple)?\nWhat are they doing now (Continuous)?",
                "x": 52, "y": 56, "width": 38, "height": 28,
                "fontSize": 15, "color": "#2C1804", "bold": False, "alignment": "center",
                "backgroundColor": "#FFF8DC", "borderColor": "#FFB347"
            }
        ]
    },
    {
        "id": "slide-12",
        "title": "Homework",
        "icon": "📋",
        "background": "#0D1B2A",
        "elements": [
            {
                "id": "el-12-1",
                "type": "text",
                "content": "📋 Home Fun!",
                "x": 5, "y": 3, "width": 90, "height": 12,
                "fontSize": 40, "color": "#FFB347", "bold": True, "alignment": "center",
                "fontFamily": "Fredoka One"
            },
            {
                "id": "el-12-2",
                "type": "card",
                "content": "🎤 Speaking\n\nRecord a video (1-2 min):\n\"What is your Hakuna Matata\nmotto this year and why?\"\nSend to teacher!",
                "x": 3, "y": 18, "width": 30, "height": 42,
                "fontSize": 15, "color": "#2C1804", "bold": False, "alignment": "center",
                "backgroundColor": "#FFFFFF", "borderColor": "#FF6B35"
            },
            {
                "id": "el-12-3",
                "type": "card",
                "content": "✍️ Writing\n\nWrite an essay (150 words):\n\"The Circle of Life\nin the Modern World\"\nHow does it work for you?",
                "x": 35, "y": 18, "width": 30, "height": 42,
                "fontSize": 15, "color": "#2C1804", "bold": False, "alignment": "center",
                "backgroundColor": "#FFFFFF", "borderColor": "#87CEEB"
            },
            {
                "id": "el-12-4",
                "type": "card",
                "content": "📝 Grammar\n\nComplete 10 sentences:\nPresent Simple or\nPresent Continuous?\n(Based on the movie!)",
                "x": 67, "y": 18, "width": 30, "height": 42,
                "fontSize": 15, "color": "#2C1804", "bold": False, "alignment": "center",
                "backgroundColor": "#FFFFFF", "borderColor": "#2E7D32"
            },
            {
                "id": "el-12-5",
                "type": "card",
                "content": "📌 Next class: Prepare a short summary using 5 new words!",
                "x": 10, "y": 65, "width": 80, "height": 12,
                "fontSize": 16, "color": "#5C2D0A", "bold": True, "alignment": "center",
                "backgroundColor": "#FFF8DC", "borderColor": "#FFB347"
            },
            {
                "id": "el-12-6",
                "type": "text",
                "content": "🦁 Thank you for your participation! 👑",
                "x": 10, "y": 82, "width": 80, "height": 10,
                "fontSize": 28, "color": "#FFB347", "bold": True, "alignment": "center",
                "fontFamily": "Fredoka One"
            }
        ]
    }
]


def get_default_slides():
    return json.loads(json.dumps(DEFAULT_SLIDES))
