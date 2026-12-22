"""
SSC CHSL Computer Knowledge practice (Tier-II, Session-I, Section-III, Module-I).

Pattern and syllabus follow the Notice of Combined Higher Secondary (10+2) Level
Examination, 2026 (ssc.gov.in, 07.09.2026), as summarised in our guide
ssc-chsl-2026-exam-pattern-syllabus: 15 questions, 3 marks each, 1 mark cut for a
wrong answer, 15 minutes, qualifying. The syllabus headings below are our split of
the notice's list (computer basics and memory, Windows and keyboard shortcuts,
MS Word, Excel and PowerPoint, internet and e-mail, e-banking, networking basics
and cyber security).

Same data shape as cgl_quant.py, so the CGL practice views and templates serve it.
Question ids are permanent and must not clash with the CGL modules (cb, co, ci).
"""
from .cgl_mocks import _q

NOTICE = {
    'name': 'Notice of Combined Higher Secondary (10+2) Level Examination, 2026',
    'date': '7 September 2026',
    'url': 'https://ssc.gov.in/home/notice-board',
}

PATTERN = [
    ('Tier-I', 'No computer section', '-', '-', '-',
     'Tier-I has English, reasoning, maths and general awareness only'),
    ('Tier-II, Session-I', 'Computer Knowledge Test (Section-III, Module-I)', '15 questions, 45 marks (3 each)',
     '15 minutes', '1 mark cut for each wrong answer', 'Qualifying: you must pass it'),
]

SYLLABUS = [
    ('Computer basics', [
        ('Parts of a computer: CPU, input and output devices', 'computer-basics', None, ''),
        ('Memory: RAM, ROM, cache, storage and units', 'computer-basics', None, ''),
        ('Software, and binary numbers', 'computer-basics', None, ''),
    ]),
    ('Windows and MS Office', [
        ('Windows and File Explorer', 'windows-ms-office', None, ''),
        ('Keyboard shortcuts', 'windows-ms-office', None, ''),
        ('MS Word, Excel and PowerPoint', 'windows-ms-office', None, ''),
    ]),
    ('Internet and e-mail', [
        ('Web browsing, searching, downloading and uploading', 'internet-security', None, ''),
        ('Managing an e-mail account', 'internet-security', None, ''),
        ('e-Banking', 'internet-security', None, ''),
    ]),
    ('Networking and cyber security', [
        ('Networking devices and protocols', 'internet-security', None, ''),
        ('Threats (virus, worm, Trojan, phishing) and how to prevent them', 'internet-security', None, ''),
    ]),
]

TOPICS = [
    {
        'slug': 'computer-basics',
        'name': 'Computer Basics and Memory',
        'name_hi': 'कंप्यूटर की मूल बातें और मेमोरी',
        'tutorial': None,
        'title': 'SSC CHSL Computer Basics: 12 Practice Questions',
        'h1': 'SSC CHSL Computer Basics: CPU, Memory, Devices and Binary',
        'meta': 'SSC CHSL computer basics practice: CPU, RAM and ROM, memory units, input and output devices, '
                'software and binary, with 12 questions and explanations.',
        'why': 'Computer basics give the easiest marks in the Computer Knowledge Test. The same facts about the CPU, '
               'memory and devices are asked again and again, and one evening of revision covers most of them.',
        'must_know': [
            'The CPU has three parts: the Arithmetic Logic Unit (ALU) does calculations and comparisons, the Control '
            'Unit directs the other parts, and registers hold the data being worked on right now.',
            'Memory from fastest to slowest: registers, cache, RAM (main memory), then secondary storage such as an '
            'SSD or hard disk. The faster the memory, the smaller and costlier it is.',
            'RAM is volatile: it loses its contents when the power goes off. ROM is non-volatile and holds the '
            'start-up instructions (firmware such as the BIOS).',
            'Units: 1 nibble = 4 bits, 1 byte = 8 bits. In computer usage 1 KB = 1024 bytes, 1 MB = 1024 KB, '
            '1 GB = 1024 MB, 1 TB = 1024 GB.',
            'Input devices: keyboard, mouse, scanner, microphone, webcam, barcode reader, MICR, OMR. Output devices: '
            'monitor, printer, speaker, plotter, projector. A touch screen is both.',
            'System software runs the computer (operating system, device drivers, utilities); application software '
            'does a job for the user (word processor, spreadsheet, browser). A compiler translates a whole program '
            'before it runs, an interpreter translates and runs it line by line, and an assembler turns assembly '
            'language into machine code.',
        ],
        'shortcuts': [
            'Volatile = vanishes: RAM forgets, ROM remembers.',
            'Three readers, three jobs: MICR reads cheque numbers in magnetic ink, OMR reads marked bubbles on answer '
            'sheets, OCR reads printed text.',
            'Binary to decimal: write the place values 8, 4, 2, 1 above the digits and add the ones under a 1. '
            'So 1011 = 8 + 2 + 1 = 11.',
        ],
        'traps': [
            'The hard disk is secondary storage, not main memory. Main memory is RAM.',
            'Cache is faster than RAM, but registers inside the CPU are faster still.',
            'The bit is the smallest unit, not the byte. A nibble is half a byte.',
            'A web browser is application software, even though you use it every day like part of the system.',
        ],
        'examples': [
            ('Convert decimal 13 to binary.',
             ['Find the largest power of 2 that fits: 8. 13 - 8 = 5.',
              'Next: 4 fits into 5, leaving 1. 2 does not fit into 1. 1 fits.',
              'Mark 1 for each place used: 8, 4, 2, 1 gives 1, 1, 0, 1, so 13 = 1101.']),
            ('A file of 3 GB is how many MB?',
             ['In computer usage each step up is 1024 times the one below.',
              '3 GB = 3 x 1024 MB = 3072 MB.']),
        ],
        'summary_hi': [
            'CPU के तीन भाग: ALU (गणना), कंट्रोल यूनिट (नियंत्रण) और रजिस्टर।',
            'गति का क्रम: रजिस्टर > कैश > RAM > हार्ड डिस्क/SSD।',
            'RAM अस्थायी (volatile) है, बिजली जाते ही डेटा मिट जाता है; ROM स्थायी है।',
            '1 बाइट = 8 बिट, 1 KB = 1024 बाइट; MICR चेक पढ़ता है, OMR उत्तर-पत्रक।',
        ],
        'questions': [
            _q('cb01', 'Which of these memories loses its contents when the power is switched off?',
               ['RAM', 'ROM', 'Hard disk', 'Pen drive'],
               'RAM is volatile. ROM, hard disks and pen drives keep their data without power.'),
            _q('cb02', 'What is the full form of ALU?',
               ['Arithmetic Logic Unit', 'Arithmetic Language Unit', 'Array Logic Unit', 'Arithmetic Linear Unit'],
               'The Arithmetic Logic Unit is the part of the CPU that does calculations and comparisons.'),
            _q('cb03', 'One byte is equal to:',
               ['8 bits', '4 bits', '16 bits', '1024 bits'],
               'A byte is 8 bits. Four bits make a nibble.'),
            _q('cb04', 'Banks read the numbers printed at the bottom of a cheque with:',
               ['MICR', 'OMR', 'OCR', 'A barcode reader'],
               'MICR (Magnetic Ink Character Recognition) reads characters printed in magnetic ink on cheques.'),
            _q('cb05', 'Which of these is an output device?',
               ['Plotter', 'Scanner', 'Microphone', 'Light pen'],
               'A plotter prints large drawings. The other three send data into the computer.'),
            _q('cb06', 'Which of these is the fastest?',
               ['CPU registers', 'Cache memory', 'RAM', 'Hard disk'],
               'Registers sit inside the CPU and are the fastest; then cache, then RAM, then the hard disk.'),
            _q('cb07', 'The binary number 1101 is equal to which decimal number?',
               ['13', '11', '12', '14'],
               'Place values 8, 4, 2, 1: 8 + 4 + 0 + 1 = 13.'),
            _q('cb08', 'Which program translates a whole high-level program into machine code before it is run?',
               ['Compiler', 'Interpreter', 'Assembler', 'Loader'],
               'A compiler translates the whole program first. An interpreter works line by line; an assembler '
               'handles assembly language.'),
            _q('cb09', 'Which of these is system software?',
               ['Operating system', 'Spreadsheet', 'Web browser', 'Word processor'],
               'The operating system runs the computer itself. The others are application software.'),
            _q('cb10', 'In computer usage, 1 GB is equal to:',
               ['1024 MB', '1000 KB', '1024 KB', '1024 TB'],
               'Each unit is 1024 times the one below: 1 GB = 1024 MB.'),
            _q('cb11', 'The start-up instructions of a computer (such as the BIOS) are stored in:',
               ['ROM', 'RAM', 'Cache', 'A register'],
               'Start-up firmware must survive power cuts, so it is kept in non-volatile ROM.'),
            _q('cb12', 'The decimal number 10 written in binary is:',
               ['1010', '1001', '1100', '1110'],
               '10 = 8 + 2, so the places 8, 4, 2, 1 read 1, 0, 1, 0.'),
        ],
    },
    {
        'slug': 'windows-ms-office',
        'name': 'Windows, Shortcuts and MS Office',
        'name_hi': 'विंडोज़, शॉर्टकट और एमएस ऑफिस',
        'tutorial': None,
        'title': 'SSC CHSL MS Office and Shortcuts: 12 Questions',
        'h1': 'SSC CHSL Windows, Keyboard Shortcuts, Word, Excel and PowerPoint',
        'meta': 'SSC CHSL practice on Windows, keyboard shortcuts, MS Word, Excel and PowerPoint: the shortcuts and '
                'formulas that are asked, traps, and 12 questions.',
        'why': 'Shortcut and MS Office questions are pure recall. If you use a computer, test yourself on the '
               'shortcuts below; if you do not, learn them in groups, because they follow simple patterns.',
        'must_know': [
            'Everywhere: Ctrl+C copy, Ctrl+X cut, Ctrl+V paste, Ctrl+Z undo, Ctrl+Y redo, Ctrl+A select all, '
            'Ctrl+S save, Ctrl+P print, Ctrl+F find, Ctrl+N new file.',
            'Word: Ctrl+B bold, Ctrl+I italic, Ctrl+U underline; Ctrl+L left, Ctrl+E centre, Ctrl+R right and '
            'Ctrl+J justify; Ctrl+H find and replace; F7 spelling and grammar; F1 help.',
            'Windows: Alt+Tab switches between open windows, Alt+F4 closes the active window, Windows key+D shows '
            'the desktop, Windows key+E opens File Explorer, Windows key+L locks the computer, F2 renames a file. '
            'Delete sends a file to the Recycle Bin; Shift+Delete removes it permanently.',
            'Excel: a file is a workbook, which holds worksheets. A cell is where a column meets a row, named by '
            'column letter and row number (B3). Every formula starts with =. Common functions: SUM, AVERAGE, '
            'COUNT, MAX, MIN.',
            'Excel references: A1 changes when a formula is copied (relative), $A$1 never changes (absolute), and '
            '$A1 or A$1 fix only the column or only the row (mixed).',
            'PowerPoint: F5 starts the slide show from the first slide, Shift+F5 from the current slide, '
            'Ctrl+M adds a new slide. File types: .docx (Word), .xlsx (Excel), .pptx (PowerPoint).',
        ],
        'shortcuts': [
            'Most Ctrl shortcuts use the first letter of the action: B bold, I italic, U underline, S save, '
            'P print, F find, N new.',
            'The odd ones out are the ones asked most: Ctrl+E for centre, Ctrl+H for replace, Ctrl+Z for undo, '
            'Ctrl+V for paste.',
            'In Excel, read $ as "lock": whatever comes right after it stays fixed when you copy the formula.',
        ],
        'traps': [
            'Ctrl+H in Word is Find and Replace, not Help. Help is F1.',
            'Shift+Delete skips the Recycle Bin, so the file cannot be restored from there.',
            'COUNT counts only cells holding numbers; COUNTA counts every cell that is not empty.',
            'F5 starts the slide show from the first slide, not from the slide you are on (that is Shift+F5).',
        ],
        'examples': [
            ('Cell C1 holds =A1*$B$1. You copy it down to C2. What does C2 hold?',
             ['A1 is relative, so it moves down one row and becomes A2.',
              '$B$1 is absolute, so it stays $B$1.',
              'C2 holds =A2*$B$1.']),
            ('You want to delete a file so that it cannot be restored from the Recycle Bin. What do you press?',
             ['Delete alone moves the file to the Recycle Bin, from where it can be restored.',
              'Shift+Delete deletes it permanently, after a confirmation.']),
        ],
        'summary_hi': [
            'Ctrl+C कॉपी, Ctrl+X कट, Ctrl+V पेस्ट, Ctrl+Z अनडू, Ctrl+Y रीडू।',
            'Word में Ctrl+E बीच में (centre), Ctrl+H ढूँढें और बदलें; मदद F1 है।',
            'Excel में हर सूत्र = से शुरू होता है; $A$1 कॉपी करने पर नहीं बदलता।',
            'PowerPoint में F5 पहली स्लाइड से, Shift+F5 मौजूदा स्लाइड से शो शुरू करता है।',
        ],
        'questions': [
            _q('co01', 'Which shortcut undoes the last action?',
               ['Ctrl+Z', 'Ctrl+Y', 'Ctrl+U', 'Ctrl+X'],
               'Ctrl+Z undoes. Ctrl+Y redoes, Ctrl+U underlines and Ctrl+X cuts.', fixed=True, ans=0),
            _q('co02', 'In MS Word, pressing Ctrl+E:',
               ['Centre-aligns the text', 'Opens the Edit menu', 'Erases the selected text', 'Exports the file'],
               'Ctrl+E centres the selected paragraph. Ctrl+L, Ctrl+R and Ctrl+J align left, right and justified.'),
            _q('co03', 'Which key combination closes the active window in Windows?',
               ['Alt+F4', 'Alt+Tab', 'Ctrl+Esc', 'Shift+F4'],
               'Alt+F4 closes the active window. Alt+Tab switches windows; Ctrl+Esc opens the Start menu.'),
            _q('co04', 'Which keys delete a file permanently, without sending it to the Recycle Bin?',
               ['Shift+Delete', 'Ctrl+Delete', 'Alt+Delete', 'Delete'],
               'Shift+Delete skips the Recycle Bin. Delete alone moves the file there.'),
            _q('co05', 'Which formula correctly adds the values in cells A1 to A5 in Excel?',
               ['=SUM(A1:A5)', 'SUM(A1:A5)', '=ADD(A1:A5)', '=SUM(A1-A5)'],
               'A formula must start with =, the function is SUM, and a range is written with a colon.', fixed=True, ans=0),
            _q('co06', 'Which cell reference stays the same when a formula is copied to other cells?',
               ['A1', '#A1', '&A&1', '$A$1'],
               '$A$1 is an absolute reference. A1 is relative and changes when copied.', fixed=True, ans=3),
            _q('co07', 'In PowerPoint, which key starts the slide show from the first slide?',
               ['F5', 'Shift+F5', 'F7', 'F2'],
               'F5 starts from the first slide; Shift+F5 starts from the current slide.'),
            _q('co08', 'What is the default file extension of a document saved in MS Word 2007 or later?',
               ['.docx', '.xlsx', '.pptx', '.txt'],
               '.docx is Word, .xlsx is Excel and .pptx is PowerPoint.'),
            _q('co09', 'In MS Word, Ctrl+H opens:',
               ['Find and Replace', 'Help', 'Insert Hyperlink', 'Header and Footer'],
               'Ctrl+H opens the Replace tab of Find and Replace. Help is F1.'),
            _q('co10', 'In a spreadsheet, the box where a row and a column meet is called a:',
               ['Cell', 'Range', 'Worksheet', 'Workbook'],
               'A cell is one box, such as B3. A range is a group of cells; a workbook holds worksheets.'),
            _q('co11', 'Which key renames the selected file in Windows File Explorer?',
               ['F2', 'F5', 'F4', 'F1'],
               'F2 renames. F5 refreshes the view and F1 opens help.', fixed=True, ans=0),
            _q('co12', 'Which Excel function counts only the cells that contain numbers?',
               ['COUNT', 'COUNTA', 'SUM', 'MAX'],
               'COUNT counts numeric cells. COUNTA counts all cells that are not empty.'),
        ],
    },
    {
        'slug': 'internet-security',
        'name': 'Internet, E-mail and Cyber Security',
        'name_hi': 'इंटरनेट, ई-मेल और साइबर सुरक्षा',
        'tutorial': None,
        'title': 'SSC CHSL Internet and Cyber Security: 12 Questions',
        'h1': 'SSC CHSL Internet, E-mail, Networking and Cyber Security',
        'meta': 'SSC CHSL practice on the internet, e-mail, networking devices and protocols, e-banking and cyber '
                'security threats, with 12 questions and explanations.',
        'why': 'This part mixes everyday knowledge (e-mail, browsing, online banking) with a short list of terms '
               '(protocols, network devices, kinds of malware). Learn the pairs below and most questions become '
               'one-line answers.',
        'must_know': [
            'The internet is the worldwide network; the World Wide Web is one service on it. A browser (Chrome, '
            'Edge, Firefox) opens web pages; a search engine finds them.',
            'Protocols: HTTP carries web pages and HTTPS is its encrypted version; FTP transfers files; SMTP sends '
            'e-mail; POP3 and IMAP receive it (IMAP keeps mail on the server, so it stays in step on every device).',
            'E-mail: people in To and CC can see each other; people in BCC are hidden from the other recipients.',
            'Networks by size: PAN (personal), LAN (local, such as one office), MAN (a city), WAN (wide; the '
            'internet is the largest WAN).',
            'Devices: a modem converts digital signals to analog and back; a switch connects devices inside a LAN; '
            'a router connects different networks and forwards data between them. DNS turns a domain name into '
            'an IP address. An IPv4 address is 32 bits long and an IPv6 address 128 bits.',
            'Threats: a virus attaches itself to a file and spreads when the file runs; a worm spreads by itself '
            'over a network; a Trojan looks useful but hides harmful code; phishing uses fake messages or sites to '
            'steal passwords and OTPs; ransomware locks your files and demands money. Protection: antivirus, a '
            'firewall, updates, strong passwords, two-factor login, and never sharing an OTP.',
            'e-Banking: UPI and IMPS move money instantly, at any hour; NEFT settles in half-hourly batches; RTGS is '
            'for amounts of Rs 2 lakh and more.',
        ],
        'shortcuts': [
            'S in SMTP stands for "send": SMTP sends, POP3 and IMAP receive.',
            'Virus needs a host file, worm needs no help, Trojan comes disguised as a gift.',
            'Sizes in order: Personal, Local, Metropolitan, Wide.',
        ],
        'traps': [
            'The internet and the World Wide Web are not the same thing.',
            'A firewall filters network traffic; it does not remove viruses from files. That is the antivirus.',
            'The HTTPS padlock means the connection is encrypted, not that the site is genuine. Phishing sites can '
            'use HTTPS too.',
            'A router joins different networks; a switch joins devices within one network.',
        ],
        'examples': [
            ('An e-mail says your bank account will be blocked today unless you click a link and enter your OTP. '
             'What is this, and what should you do?',
             ['Urgency, a link and a request for an OTP are the signs of phishing.',
              'Banks never ask for an OTP or password by e-mail or phone.',
              'Do not click; report it to your bank, and if you have already shared details, call the national '
              'cyber crime helpline 1930.']),
            ('You read your e-mail on a phone and a laptop and want both to show the same folders. POP3 or IMAP?',
             ['POP3 usually downloads mail to one device and removes it from the server.',
              'IMAP keeps mail on the server and keeps every device in step, so choose IMAP.']),
        ],
        'summary_hi': [
            'SMTP ई-मेल भेजता है; POP3 और IMAP ई-मेल प्राप्त करते हैं।',
            'BCC में डाले गए लोग बाकी प्राप्तकर्ताओं को नहीं दिखते; CC वाले दिखते हैं।',
            'वायरस फ़ाइल से चिपककर फैलता है, वर्म खुद नेटवर्क पर फैलता है, ट्रोजन उपयोगी दिखकर नुकसान करता है।',
            'फ़िशिंग से बचें: बैंक कभी OTP नहीं माँगता; साइबर अपराध हेल्पलाइन 1930 है।',
        ],
        'questions': [
            _q('ci01', 'Which protocol is used to send e-mail?',
               ['SMTP', 'POP3', 'IMAP', 'FTP'],
               'SMTP (Simple Mail Transfer Protocol) sends mail. POP3 and IMAP receive it; FTP transfers files.'),
            _q('ci02', 'What does DNS do?',
               ['Converts domain names into IP addresses', 'Stores e-mails on a server',
                'Removes viruses from files', 'Speeds up downloads'],
               'The Domain Name System looks up the IP address for a name such as ssc.gov.in.'),
            _q('ci03', 'Which type of network covers the largest area?',
               ['WAN', 'MAN', 'LAN', 'PAN'],
               'A Wide Area Network spans countries; the internet is the largest WAN.'),
            _q('ci04', 'Which malware copies itself across a network without needing a host file?',
               ['Virus', 'Trojan horse', 'Worm', 'Spyware'],
               'A worm spreads on its own. A virus needs a host file; a Trojan needs the user to run it.',
               fixed=True, ans=2),
            _q('ci05', 'Recipients added in which field of an e-mail are hidden from the other recipients?',
               ['BCC', 'CC', 'To', 'Subject'],
               'BCC means blind carbon copy: the other recipients cannot see those addresses.'),
            _q('ci06', 'A fake e-mail that looks like it is from your bank and asks for your password is an example of:',
               ['Phishing', 'Ransomware', 'A worm', 'Adware'],
               'Phishing tricks people into giving away passwords, card numbers or OTPs.'),
            _q('ci07', 'Which device converts digital signals into analog signals and back, for a telephone or cable line?',
               ['Modem', 'Router', 'Switch', 'Hub'],
               'Modem = modulator-demodulator. A router joins networks and a switch joins devices in a LAN.'),
            _q('ci08', 'How long is an IPv4 address?',
               ['16 bits', '64 bits', '32 bits', '128 bits'],
               'IPv4 addresses are 32 bits; IPv6 addresses are 128 bits.', fixed=True, ans=2),
            _q('ci09', 'What does HTTPS add to HTTP?',
               ['It encrypts the data sent between browser and site', 'It makes pages load without the internet',
                'It blocks all advertisements', 'It doubles the download speed'],
               'The S stands for secure: the connection is encrypted. It does not prove the site is genuine.'),
            _q('ci10', 'Which of these filters traffic to block unauthorised access to a network?',
               ['Firewall', 'Compiler', 'Web browser', 'Spreadsheet'],
               'A firewall checks incoming and outgoing traffic against rules and blocks what is not allowed.'),
            _q('ci11', 'Which payment system is meant for transfers of Rs 2 lakh and more?',
               ['RTGS', 'NEFT', 'IMPS', 'UPI'],
               'RTGS (Real Time Gross Settlement) has a minimum of Rs 2 lakh. NEFT, IMPS and UPI take smaller amounts.'),
            _q('ci12', 'Which of these is a web browser?',
               ['Mozilla Firefox', 'Google Search', 'Linux', 'Microsoft Excel'],
               'Firefox is a browser. Google Search is a search engine, Linux an operating system and Excel a '
               'spreadsheet.'),
        ],
    },
]

TOPICS_BY_SLUG = {t['slug']: t for t in TOPICS}
