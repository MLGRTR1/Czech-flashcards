import csv
import html
import json
from pathlib import Path

OUT_DIR = Path("/Users/rani/.gemini/antigravity/scratch/czech-medical-flashcards")
OUT_DIR.mkdir(parents=True, exist_ok=True)

# (category, english, czech, notes)
RAW_CARDS = [
    # =========================================================================
    # 1. QUESTIONS (Past papers + Anamnéza + Příznaky nemocí)
    # =========================================================================
    # Personal details
    ("Questions", "What is your name?", "Jak se jmenujete?", "jméno a příjmení"),
    ("Questions", "When were you born?", "Kdy jste se narodil(a)?", "věk = age"),
    ("Questions", "What year were you born?", "Můžete mi říct ročník svého narození?", "ročník narození = birth year"),
    ("Questions", "Where do you live?", "Kde bydlíte?", "bydliště = residence"),
    ("Questions", "Are you married?", "Jste ženatý (vdaná)?", "ženatý (m.) / vdaná (f.)"),
    ("Questions", "What do you do? What is your occupation?", "Co děláte? Jaké máte zaměstnání?", ""),

    # Presenting complaints & Pain
    ("Questions", "Why were you admitted to hospital?", "Proč vás přijali do nemocnice?", "důvod přijetí"),
    ("Questions", "Why did you come to hospital?", "Proč jste přišel (přišla) do nemocnice?", ""),
    ("Questions", "Does anything hurt right now?", "Bolí vás momentálně něco?", ""),
    ("Questions", "Does / did anything hurt you?", "Bolí / bolelo vás něco?", ""),
    ("Questions", "Do you have any pains?", "Máte nějaké bolesti?", "bolesti (acc. pl.)"),
    ("Questions", "When did it hurt last?", "Kdy to bolelo naposledy?", ""),
    ("Questions", "When & how did the pain / your problems start?", "Kdy a jak ta bolest začala? / Kdy a jak začaly vaše potíže?", ""),
    ("Questions", "When did the pain come for the first time?", "Kdy přišla ta bolest poprvé?", ""),
    ("Questions", "Did the pain start suddenly or gradually?", "Začala (Přišla) ta bolest náhle nebo postupně? / Začalo to bolet náhle nebo postupně?", ""),
    ("Questions", "How long (since when) have you had the pain?", "Jak dlouho (od kdy) vás to bolí? / Jak dlouho ta bolest trvá?", ""),
    ("Questions", "How often does it hurt? Constantly or only sometimes?", "Jak často vás to bolí? Pořád nebo jenom někdy?", ""),
    ("Questions", "Does the pain change during the day?", "Mění se ta bolest během dne?", "během + genitive"),
    ("Questions", "Does the pain wake you up at night?", "Budí vás ta bolest v noci?", ""),
    ("Questions", "Do you wake up often?", "Budíte se často?", ""),
    ("Questions", "Where does it hurt? Show me where it hurts.", "Kde vás to bolí? Ukažte mi, kde to bolí.", ""),
    ("Questions", "Does the pain radiate anywhere? Where?", "Šíří se ta bolest někam? Kam?", ""),
    ("Questions", "What is the pain like? Is it sharp, dull, burning, squeezing?", "Jaká je ta bolest? Je ostrá, tupá, pálivá, svíravá?", ""),
    ("Questions", "Can you describe the pain?", "Můžete (mi) popsat tu bolest? / Můžete ji popsat?", "tu bolest (acc. f.)"),
    ("Questions", "Is the pain severe? Does it hurt a lot?", "Je ta bolest silná? Bolí vás to moc?", ""),
    ("Questions", "Is it as painful as yesterday?", "Je to tak bolestivé jako včera?", ""),
    ("Questions", "Does it hurt more now?", "Bolí vás to teď víc?", ""),
    ("Questions", "Do you have a burning pain in the chest?", "Máte pálivou bolest na hrudníku?", "na + locative"),
    ("Questions", "What caused / causes the pain? Does anything bring the pain on?", "Co způsobilo / způsobuje tu bolest? / Způsobuje (Vyvolává) něco tu bolest?", ""),
    ("Questions", "Does anything make the pain better / relieve the pain?", "Zlepšuje / Zmírňuje něco tu bolest? / Po čem je ta bolest lepší?", ""),
    ("Questions", "Does anything make the pain worse / aggravate the pain?", "Zhoršuje něco tu bolest? / Po čem je ta bolest horší?", ""),
    ("Questions", "Does it hurt at rest or during exertion?", "Bolí / bolelo to v klidu nebo při námaze? / Zhoršuje se ta bolest v klidu nebo při námaze?", "v klidu, při námaze (locative)"),
    ("Questions", "Does it hurt before or after a meal? / Does it have any association with food?", "Bolí to před jídlem nebo po jídle? / Souvisí to nějak s jídlem?", "před + instr., po + loc., s + instr."),
    ("Questions", "Does it hurt when you inhale?", "Bolí to, když se nadechnete? / Bolí vás to při nádechu?", ""),
    ("Questions", "Did anything similar happen to you in the past / before?", "Stalo se vám něco podobného v minulosti? / Stalo se vám to někdy předtím?", ""),

    # Associated symptoms (Příznaky nemocí + Anamnéza)
    ("Questions", "Do you have any other problems?", "Máte nějaké jiné potíže?", ""),
    ("Questions", "Do you feel tired often?", "Cítíte se často unavený / unavená?", "cítit se + nom. adj."),
    ("Questions", "Do you feel fatigue all day?", "Cítíte únavu celý den?", "cítit + acc. noun"),
    ("Questions", "How long have you been weak?", "Jak dlouho jste slabý / slabá?", ""),
    ("Questions", "Do you feel weakness when walking?", "Cítíte slabost při chůzi?", "cítit + acc.; při + loc."),
    ("Questions", "Have you been sleeping well lately? Do you have sleeping problems?", "Spíte / spal(a) jste dobře v poslední době? / Máte nějaké potíže se spaním?", ""),
    ("Questions", "How long have you been suffering from insomnia?", "Jak dlouho trpíte nespavostí?", "trpět + instrumental"),
    ("Questions", "How many days have you had a high fever?", "Kolik dní máte vysokou horečku?", "vysokou horečku (acc. f.)"),
    ("Questions", "Do you have fever / a temperature? What is your temperature?", "Máte horečku? / Máte teplotu? / Jaká je vaše teplota?", ""),
    ("Questions", "Do you have appetite? Is your appetite normal?", "Máte chuť k jídlu?", ""),
    ("Questions", "How long have you suffered from loss of appetite?", "Jak dlouho trpíte nechutenstvím?", "trpět + instrumental"),
    ("Questions", "When did you lose your appetite?", "Kdy jste ztratil(a) chuť (k jídlu)?", ""),
    ("Questions", "Did you eat anything before the pain started? / What did you eat before the pain?", "Jedl jste něco před bolestí? / Co jste jedl před bolestí?", "před + instrumental"),
    ("Questions", "Did you eat anything this morning / yesterday?", "Jedl/a jste něco dnes ráno / včera?", ""),
    ("Questions", "How much water did you drink today?", "Kolik vody jste dnes vypil/vypila?", "kolik + genitive (vody)"),
    ("Questions", "Have you lost / gained weight lately? Why are you losing weight?", "Zhubl(a) jste / Tloustnete v poslední době? Víte, proč hubnete / jste zhubl(a)?", "O kolik kilogramů jste zhubnul/a?"),
    ("Questions", "Do you have nausea? Do you feel nausea after food?", "Je vám nevolno (špatně od žaludku)? / Cítíte nevolnost po jídle?", ""),
    ("Questions", "Does the nausea often last for a few hours?", "Trvá nevolnost často několik hodin?", ""),
    ("Questions", "How many times did you vomit? Did you vomit before or after food?", "Kolikrát jste zvracel(a)? Zvracíte / zvracel(a) jste po jídle nebo před jídlem?", ""),
    ("Questions", "Do you have heartburn?", "Pálí vás žáha? / Máte pálení žáhy?", ""),
    ("Questions", "Is your stool normal? Do you have regular bowel movements?", "Máte normální stolici? Chodíte pravidelně na stolici?", ""),
    ("Questions", "Do you have diarrhea?", "Máte průjem?", ""),
    ("Questions", "Is there blood or mucus in your stool?", "Je ve stolici krev nebo hlen? / Máte ve stolici krev nebo hlen?", "ve stolici (locative)"),
    ("Questions", "Do you have any problems with urination?", "Máte nějaké potíže s močením?", "s + instrumental"),
    ("Questions", "Do you have dizziness? How often?", "Máte závratě? Jak často máte závratě?", ""),
    ("Questions", "Does / did your head spin?", "Točí se (motá se) / točila se (motala se) vám hlava?", ""),
    ("Questions", "Do you cough recently / all the time / sometimes / at night?", "Kašlete v poslední době? / Kašlete pořád nebo jenom někdy / v noci?", ""),
    ("Questions", "What kind is your cough? Wet or dry?", "Jaký je ten kašel? Vlhký kašel nebo suchý kašel? (Máte suchý kašel?)", ""),
    ("Questions", "Do you cough up blood or phlegm?", "Vykašláváte / kašlete krev nebo hlen?", ""),
    ("Questions", "Do you have shortness of breath (dyspnea)? How long?", "Jste dušný / dušná? Jak dlouho máte dušnost?", ""),
    ("Questions", "Do you have shortness of breath at rest / walking uphill?", "Máte dušnost v klidu / při chůzi do schodů?", ""),
    ("Questions", "Do you have palpitations?", "Buší / bušilo vám srdce?", "bušení srdce = palpitations"),
    ("Questions", "Do you have swollen legs / swellings of the ankle or foot?", "Máte oteklé nohy? / Máte otok(y) nohou / kotníků?", "oteklé nohy (acc pl); otok nohy (gen sg); otoky nohou (gen pl)"),
    ("Questions", "Do your hands swell? How often do you have those swellings?", "Otékají / Otekly vám ruce? Jak často máte ty otoky?", "otékat (imp.) / otéct (perf.)"),
    ("Questions", "Do you sweat only at night? Did you sweat more yesterday than usual?", "Potíte se / potil(a) jste se jenom v noci? Potil(a) jste se včera víc než obvykle?", ""),
    ("Questions", "Is the sweat cold or hot?", "Je ten pot studený nebo horký?", ""),
    ("Questions", "Do you have nosebleeds? (Does blood run from your nose?)", "Teče / Tekla vám krev z nosu? / Krvácíte často z nosu?", "téct (teču, tekl); z + genitive (z nosu)"),
    ("Questions", "When did the bleeding start? How long have you been bleeding? Is it heavy?", "Kdy začalo krvácení? Jak dlouho krvácíte / jste krvácel(a)? Máte silné krvácení?", ""),
    ("Questions", "Does your hair fall out?", "Padají vám vlasy?", ""),
    ("Questions", "Do your hands shake? How long?", "Třesou se vám ruce? Jak dlouho se vám třesou ruce?", ""),
    ("Questions", "Have you fainted / been unconscious recently?", "Byl jste v bezvědomí v poslední době?", ""),

    # Meds, Allergies, Lifestyle
    ("Questions", "Do you take any medication / painkillers?", "Berete nějaké léky? / Bral jste nějaké léky proti bolesti?", "Vzal jste si nějaký lék proti bolesti?"),
    ("Questions", "What is the medication called? What dose and how many times a day?", "Jak se jmenují ty léky? Kolikrát denně je berete? Jakou dávku berete?", ""),
    ("Questions", "Do you have any allergies? What are you allergic to?", "Máte nějakou alergii (nějaké alergie)? Na co jste alergický/á?", ""),
    ("Questions", "Are you allergic to medication, contrast media, food, dust, pollen, animals, insect stings?", "Jste alergický na nějaké léky, kontrastní látky, potraviny, prach, pyl, zvířata, bodnutí hmyzem?", ""),
    ("Questions", "How does the allergy manifest? Rash, swelling, hay fever, nausea?", "Jak se ta alergie projevuje? Máte vyrážku, otok, sennou rýmu, nevolnost?", "senná rýma = hay fever"),
    ("Questions", "Have you ever had an anaphylactic shock?", "Měl(a) jste někdy anafylaktický šok?", ""),
    ("Questions", "Do you smoke? How many cigarettes a day? How long?", "Kouříte? Kolik cigaret denně? Jak dlouho kouříte?", ""),
    ("Questions", "Does your wife smoke also? Does someone in your house smoke?", "Kouří vaše manželka také? Kouří někdo u vás doma?", ""),
    ("Questions", "Did you smoke in the past? Have you tried giving up? When & why did you stop?", "Kouřil jste v minulosti? Zkoušel jste přestat? Kdy a proč jste přestal kouřit?", ""),
    ("Questions", "Do you drink alcohol? What kind (beer, wine, spirits)? How much per week?", "Pijete alkohol? Jaký alkohol? Pivo, víno nebo tvrdý alkohol? Kolik alkoholu pijete za týden?", ""),
    ("Questions", "Have you ever taken any illicit drugs?", "Bral(a) jste někdy drogy?", ""),
    ("Questions", "Do you exercise / do any sports?", "Cvičíte? Děláte nějaký sport?", ""),
    ("Questions", "Do you eat regularly? How many times a day do you eat?", "Jíte pravidelně? Kolikrát denně jíte?", ""),

    # Past history, Family, Social
    ("Questions", "Did you have common childhood illnesses?", "Měl(a) jste běžné dětské nemoci?", ""),
    ("Questions", "Have you had chickenpox, mumps, measles, rubella, scarlet fever, diphtheria, rheumatic fever, recurrent tonsillitis?", "Měl(a) jste plané neštovice, příušnice, spalničky, zarděnky, spálu, záškrt, revmatickou horečku, časté angíny?", ""),
    ("Questions", "Did you have the flu recently?", "Měl jste nedávno chřipku?", ""),
    ("Questions", "Have you had headaches before?", "Měl jste předtím bolesti hlavy?", ""),
    ("Questions", "What adult illnesses have you had?", "Jaké nemoci v dospělosti jste měl?", ""),
    ("Questions", "Have you had a heart attack, stroke, embolism, thrombosis, cancer, stomach/intestine/kidney/neuro/psych disease?", "Měl(a) jste srdeční infarkt, mrtvici, embolii, trombózu, rakovinu, onemocnění žaludku a střev, ledvin, neurologické a psychiatrické onemocnění?", ""),
    ("Questions", "Are you currently under medical treatment?", "Léčíte se v současnosti na nějakou nemoc?", ""),
    ("Questions", "Do you suffer from diabetes, hypertension, high cholesterol, ischemic heart disease, asthma, gallbladder problems?", "Máte cukrovku, vysoký tlak, vysoký cholesterol, ischemickou chorobu srdeční, astma, potíže se žlučníkem?", ""),
    ("Questions", "Have you ever been hospitalized? When? How long? Why?", "Byl jste někdy hospitalizován? Kdy? Jak dlouho? Proč?", ""),
    ("Questions", "Have you undergone any operations? What type? When? Any after-effects?", "Podstoupil(a) jste nějaké operace? Jaké? Kdy? Máte nějaké následky?", ""),
    ("Questions", "Have you had any injuries? What type? When? Any after-effects?", "Měl(a) jste nějaké úrazy? Jaké? Kdy? Máte nějaké následky?", ""),
    ("Questions", "Are you vaccinated against tetanus, TB, polio, hepatitis B, meningitis?", "Máte očkování proti tetanu, tuberkulóze, dětské obrně, hepatitidě B, meningitidě?", "proti + dative"),
    ("Questions", "Does anyone in your family have diseases like diabetes, hypertension, cancer, or embolism?", "Má někdo ve vaší rodině nemoci jako cukrovku, hypertenzi (vysoký krevní tlak), rakovinu nebo embolii?", ""),
    ("Questions", "Are your parents alive and well? Are they under medical treatment?", "Žijou (Žijí) vaši rodiče? Jsou zdraví? Léčí se v současnosti na nějakou nemoc?", ""),
    ("Questions", "Is your father alive? Are your sisters alive? Is your daughter healthy?", "Žije váš otec / tatínek? Žijou vaše sestry? Je vaše dcera zdravá?", ""),
    ("Questions", "What did your parents / father / brother die of?", "Na co zemřeli vaši rodiče / váš otec / váš bratr?", ""),
    ("Questions", "At what age did your parents / father / sister die?", "V kolika letech zemřeli vaši rodiče / váš otec / vaše sestra?", ""),
    ("Questions", "When was your mother born?", "Kdy se narodila vaše matka / maminka?", ""),
    ("Questions", "Do you have any siblings? Are they well?", "Máte sourozence? Jsou zdraví?", ""),
    ("Questions", "Did anyone in your family have a serious illness / thyroid problems?", "Měl někdo ve vaší rodině nějakou vážnou nemoc / potíže se štítnou žlázou?", ""),
    ("Questions", "Can I ask you a few questions about your family / job?", "Můžu se vás zeptat na pár otázek o vaší rodině / o vaší práci?", ""),
    ("Questions", "Do you live in a house or a flat? What kind? Do you live alone? Who takes care of you?", "Bydlíte v domě nebo v bytě? V jakém domě bydlíte? Žijete sám (sama)? Kdo se o vás stará?", ""),
    ("Questions", "Do you have problems at work? Is your job stressful / manual / sedentary? Financial problems?", "Máte nějaké problémy v práci? Je vaše práce stresující? Máte manuální nebo sedavé zaměstnání? Máte finanční problémy?", ""),
    ("Questions", "Are you retired? How long? Old-age or disability pension?", "Jste v důchodu? Jak dlouho jste v důchodu? Máte starobní nebo invalidní důchod?", ""),

    # Gynecology & Psych
    ("Questions", "Did you ever think about committing suicide?", "Myslel jste někdy na sebevraždu?", "sebevražda = suicide"),
    ("Questions", "How many childbirths did you have and when?", "Kolikrát jste rodila a kdy? / Kolik porodů jste měla?", ""),
    ("Questions", "Have you ever been pregnant?", "Byla jste někdy těhotná?", ""),
    ("Questions", "Did you have an abortion or miscarriage?", "Měla jste interrupci nebo spontánní potrat? / Měla jste nějaké potraty?", "interrupce = abortion; spontánní potrat = miscarriage"),
    ("Questions", "Have you ever had an ectopic pregnancy?", "Měla jste někdy mimoděložní těhotenství?", ""),
    ("Questions", "Do you take contraceptives? Which?", "Berete / Užíváte nějakou antikoncepci? Jakou?", ""),

    # =========================================================================
    # 2. INSTRUCTIONS (Exam commands + Respiratory Exam Video Script)
    # =========================================================================
    ("Instructions", "If anything hurts, tell me.", "Kdyby vás něco bolelo, řekněte mi to.", "Video script: Intro"),
    ("Instructions", "Come here. / Come in.", "Pojďte sem. (Pojď sem.) / Pojďte dál.", ""),
    ("Instructions", "Sit down. / Sit down here (on the chair).", "Posaďte se. / Sedněte si sem (tady na židli).", ""),
    ("Instructions", "Lie down. / Lie down on your back.", "Položte se. / Lehněte si na záda.", ""),
    ("Instructions", "Lie down on your right / left side.", "Lehněte si na pravý / levý bok.", ""),
    ("Instructions", "Strip to your underwear / to the waist.", "Svlékněte se do spodního prádla / do půl těla.", ""),
    ("Instructions", "Take off the gown, down to the waist, so I can see your chest.", "Sundejte si anděla, do pasu, abych viděla hrudník.", "anděl = hospital gown (Video script)"),
    ("Instructions", "Do you want me to cover you? Are you cold?", "Chcete, abych vás zakryla? Je vám zima?", "Video script"),
    ("Instructions", "Take off your shirt / glasses / shoes / trousers / jacket.", "Sundejte si tričko / brýle / boty / kalhoty / bundu. (Můžete si sundat ...)", "Vezměte si brýle = Put on your glasses"),
    ("Instructions", "Put on the pyjamas.", "Oblékněte si pyžamo.", ""),
    ("Instructions", "You can get dressed, but don't tie the gown yet. I need to examine your back.", "Můžete se obléct, ale anděla ještě nezavazujte. Musím vám vyšetřit záda.", "Video script"),
    ("Instructions", "You can tie the gown. Do you want help with that?", "Můžete si zavázat anděla. Budete s tím chtít pomoct?", "Video script"),
    ("Instructions", "Roll up your sleeve (pyjama).", "Vyhrňte si rukáv (pyžamo).", ""),
    ("Instructions", "Relax (release) your abdomen (abdominal muscles).", "Uvolněte břicho (svaly na břichu).", ""),
    ("Instructions", "Swallow, please.", "Polkněte, prosím. (Polkni.)", "polknout (perf.) / polykat (imp.)"),
    ("Instructions", "Open / close your mouth.", "Otevřete / zavřete ústa.", ""),
    ("Instructions", "Open your mouth. Lift your tongue to the roof of your mouth.", "Otevřete ústa. Zvedněte jazyk k patru.", "patro = roof of mouth (Video script)"),
    ("Instructions", "Show me your tongue. / Put out your tongue.", "Ukažte mi jazyk. / Vyplázněte jazyk.", ""),
    ("Instructions", "Smile, please.", "Usmějte se, prosím.", ""),
    ("Instructions", "Look at me. Pull down your lower eyelids.", "Podívejte se na mě. Stáhněte si dolní víčka.", "dolní víčka = lower eyelids (Video script)"),
    ("Instructions", "Cover your left / right eye / both eyes.", "Zakryjte si levé oko / pravé oko / obě oči.", ""),
    ("Instructions", "Turn (rotate) your head to the right / left.", "Otočte (Dejte) hlavu doprava / doleva. / Otočte hlavu na levou stranu.", ""),
    ("Instructions", "Tilt your head backward / to the right, now left.", "Zakloňte hlavu. / Ukloňte hlavu doprava, teď doleva.", ""),
    ("Instructions", "Put your hands in my palms and turn them over.", "Dejte svoje ruce do mých dlaní a otočte.", "Video script: Hands"),
    ("Instructions", "Stretch your arms out, bring your hands together, make a little heart.", "Předpažte a přitáhněte ruce k sobě. Udělejte srdíčko.", "Video script: Hands (clubbing test)"),
    ("Instructions", "Put your hands in your lap.", "Položte ruce do klína.", "klín = lap (Video script)"),
    ("Instructions", "Move your arms a little away from your body.", "Dejte ruce trošku od těla.", "Video script: Chest/axilla"),
    ("Instructions", "Raise your hands above your head. / Can you raise your hands?", "Zvedněte obě ruce nad hlavu. / Dejte ruce nahoru. / Můžete zvednout ruce?", ""),
    ("Instructions", "Lean forward.", "Předkloňte se.", ""),
    ("Instructions", "Hunch over and cross your arms over your chest.", "Nahrbte se a překřižte ruce na hrudníku.", "Video script: Back"),
    ("Instructions", "Stretch your arms forward.", "Předpažte.", ""),
    ("Instructions", "Bend your left knee / knees.", "Pokrčte (Ohněte) levé koleno / kolena.", ""),
    ("Instructions", "Stretch your legs.", "Natáhněte si nohy.", ""),
    ("Instructions", "Pull your knees to your chest.", "Přitáhněte si kolena k hrudníku.", ""),
    ("Instructions", "Clench your fist.", "Sevřete ruku v pěst.", ""),
    ("Instructions", "Try to stand.", "Zkuste se postavit (na nohy).", ""),
    ("Instructions", "Take a deep breath (and breathe out). Once more.", "Zhluboka se nadechněte (a vydechněte). A ještě jednou.", "Video script"),
    ("Instructions", "Breathe deeply through your open mouth.", "Zhluboka dýchejte otevřenými ústy.", "otevřenými ústy (instrumental) — Video script"),
    ("Instructions", "Hold your breath. Don't breathe.", "Zadržte dech, nedýchejte.", ""),
    ("Instructions", "Breathe according to my instructions.", "Dýchejte podle mých instrukcí.", "podle + genitive"),
    ("Instructions", "Every time I put the stethoscope on, say the word 'Brno' out loud.", "Pokaždé, když položím fonendoskop, řekněte nahlas slovo „Brno“.", "Video script"),
    ("Instructions", "Say Brno again when I put my hands on you.", "Znovu řekněte Brno, když na vás položím ruce.", "Video script"),
    ("Instructions", "Show me please where exactly it hurts.", "Ukažte mi prosím, kde přesně to bolí.", ""),
    ("Instructions", "Now I'll touch your neck.", "Teď se vás dotknu na krku.", "dotknout se + genitive (Video script)"),
    ("Instructions", "I will take your pulse.", "Změřím tepovou frekvenci.", "Video script"),
    ("Instructions", "I'll put my hands on your chest.", "Položím vám ruce na hrudník.", "Video script"),
    ("Instructions", "Now I'll check the lymph nodes in your armpits (and above the collarbones).", "Teď vám vyšetřím uzliny v podpaží (a tady nad klíčky).", "podpaží = armpits; klíčky = collarbones (Video script)"),
    ("Instructions", "I'll tap on you a bit. And from the sides.", "Trošku na vás poklepu. A ještě ze stran.", "Video script"),
    ("Instructions", "Now I'll listen with the stethoscope.", "Teď si vás poslechnu fonendoskopem.", "fonendoskopem (instrumental) — Video script"),
    ("Instructions", "I will check your feet now. / Can I examine your right ear?", "Teď vám vyšetřím nohy. / Můžu vám vyšetřit pravé ucho?", ""),
    ("Instructions", "Can I listen to your lungs? / Can I palpate your neck / left leg?", "Můžu si poslechnout vaše plíce? / Můžu vám pohmatat krk / levou nohu?", ""),
    ("Instructions", "Do you have any questions for me? Do you feel well?", "Máte na mě nějaké otázky? Cítíte se dobře?", "Video script: End"),
    ("Instructions", "Thank you very much for your cooperation. Goodbye.", "Děkuji vám moc za ochotnou spolupráci. Na shledanou.", "Video script: End"),
    ("Instructions", "Does your belly hurt anywhere?", "Bolí vás někde břicho?", "Video script: Lying down"),

    # =========================================================================
    # 3. PATIENT STATEMENTS & SYMPTOMS
    # =========================================================================
    ("Patient Statements", "The cough stopped 2 days ago.", "Kašel přestal před dvěma dny.", "před + instrumental"),
    ("Patient Statements", "Last year I fractured (broke) my right arm.", "Loni jsem si zlomil/a pravou ruku.", ""),
    ("Patient Statements", "I noticed that there was mucus in the stools.", "Všiml jsem si, že ve stolici byl hlen. (Všiml jsem si, že jsem měl ve stolici hlen.)", "všimnout si + gen."),
    ("Patient Statements", "Not long ago (Recently) I had an operation of the appendix.", "Nedávno jsem měl/a operaci slepého střeva. (Nedávno jsem byl/a na operaci slepého střeva.)", ""),
    ("Patient Statements", "I had a gallbladder operation.", "Měla jsem operaci žlučníku.", ""),
    ("Patient Statements", "At the age of 80, they took my tonsils out.", "V osmdesáti letech mi vzali krční mandle.", ""),
    ("Patient Statements", "I often had tonsillitis, at the age of 16 I had my tonsils taken out.", "Měla jsem často angínu, v 16 letech mi vzali krční mandle.", ""),
    ("Patient Statements", "I don't have appetite because my stomach constantly bothers me.", "Nemám chuť k jídlu, protože se mi pořád zvedá žaludek.", ""),
    ("Patient Statements", "I have heartburn. / I often have heartburn.", "Pálí mě žáha. / Mám pálení žáhy. / Často mě pálí žáha.", ""),
    ("Patient Statements", "My head spins. / I feel dizzy.", "Točí se mi hlava. / Motá se mi hlava. / Mám závratě.", ""),
    ("Patient Statements", "I feel sick (for the whole day).", "Je mi (celý den) špatně. / Cítím se na zvracení celý den.", ""),
    ("Patient Statements", "I can't clench my fist.", "Nemůžu sevřít ruku v pěst.", ""),
    ("Patient Statements", "I cannot stand on my feet.", "Nemůžu se postavit na nohy.", ""),
    ("Patient Statements", "My hair is falling out.", "Padají mi vlasy.", ""),
    ("Patient Statements", "I have a tremor in my hands / My hands shake.", "Třesou se mi ruce.", ""),
    ("Patient Statements", "I have enlarged / swollen lymph nodes in the groin.", "Mám zvětšené (oteklé) uzliny v tříslech.", ""),
    ("Patient Statements", "I have put on weight.", "Přibrala jsem na váze.", ""),
    ("Patient Statements", "Yes, I have warm reddish joints.", "Ano, mám teplé a zarudlé klouby.", ""),
    ("Patient Statements", "I think my head hurts during menstruation / is related to menstruation.", "Myslím, že moje bolesti hlavy souvisí s menstruací. (Myslím, že mě bolí hlava při menstruaci.)", ""),
    ("Patient Statements", "I have bruises on the whole body. / Bruise on thigh.", "Mám modřiny po celém těle. / Modřina na stehně.", ""),
    ("Patient Statements", "Five years ago, I had a spine injury.", "Před pěti lety jsem měl/a úraz páteře.", ""),
    ("Patient Statements", "It hurts me when I stand.", "Bolí mě to, když stojím.", ""),
    ("Patient Statements", "I have pain when I inhale.", "Bolí mě při nádechu. / Bolí mě, když se nadechnu. / Mám bolesti při nádechu.", ""),
    ("Patient Statements", "I don't know what caused your pain.", "Nevím, co způsobilo vaši bolest.", ""),
    ("Patient Statements", "Except the embolism I had no other health problems.", "Kromě embolie jsem neměl/neměla jiné potíže.", "kromě + genitive"),
    ("Patient Statements", "In my childhood, I had chickenpox.", "V dětství jsem měl/měla neštovice.", ""),
    ("Patient Statements", "I stopped smoking because last year I had a stroke.", "Přestal/a jsem kouřit, protože jsem vloni měl/měla mrtvici.", ""),
    ("Patient Statements", "My grandfather had a heart defect, but I don't know which.", "Můj dědeček měl srdeční vadu, ale nevím, jakou.", ""),
    ("Patient Statements", "Yes, I can manage it myself, thank you.", "Ano, zvládnu to sám, děkuju.", "Video script: End"),

    # =========================================================================
    # 4. BASIC CLINIC COMMUNICATION (Na interně + 16 key sentences)
    # =========================================================================
    ("Clinic Communication", "We are foreign students. We have been studying medicine for 3 years.", "My jsme zahraniční studenti. Studujeme medicínu třetí rok.", ""),
    ("Clinic Communication", "Excuse me, I don't speak / understand Czech very well.", "Promiňte, nemluvím / nerozumím moc dobře česky.", ""),
    ("Clinic Communication", "Please speak more slowly, I didn't understand you.", "Prosím, mluvte pomaleji, nerozuměl jsem vám.", ""),
    ("Clinic Communication", "I don't know what that word means. Can you say it differently?", "Nevím, co znamená to slovo. Můžete to říct jinak?", ""),
    ("Clinic Communication", "Can I ask about your health problems?", "Můžu se zeptat na vaše zdravotní problémy?", ""),
    ("Clinic Communication", "Can I ask you a few questions?", "Můžu vám položit / dát několik otázek?", ""),
    ("Clinic Communication", "How are you doing?", "Jak se vám daří?", ""),
    ("Clinic Communication", "Do you feel worse than yesterday?", "Cítíte se hůř než včera?", ""),
    ("Clinic Communication", "I will examine you to find out why you have these problems.", "Vyšetřím vás, abych zjistil, proč máte ty potíže.", ""),
    ("Clinic Communication", "Please lie down here, I will examine your abdomen.", "Prosím, lehněte si sem, vyšetřím vám břicho.", ""),
    ("Clinic Communication", "Can you show / tell me where it hurts.", "Můžete mi ukázat / říct, kde to bolí.", ""),
    ("Clinic Communication", "Don't worry, it will be a bit unpleasant, but it won't take very long.", "Nebojte se, bude to trochu nepříjemné, ale nebude to trvat moc dlouho.", ""),
    ("Clinic Communication", "Unfortunately you will have to go for another examination.", "Bohužel budete muset jít na další vyšetření.", ""),
    ("Clinic Communication", "You don't need to be afraid, everything is / will be fine.", "Nemusíte mít strach, všechno je / bude v pořádku.", ""),
    ("Clinic Communication", "I think it is nothing serious.", "Myslím, že to není nic vážného.", ""),
    ("Clinic Communication", "Mrs. Suchá, I hope you get well soon.", "Paní Suchá, doufám, že se brzy uzdravíte.", ""),
    ("Clinic Communication", "I found out that the patient had an enlarged liver.", "Zjistila jsem, že pacient měl zvětšená játra.", "Na interně"),
    ("Clinic Communication", "The patient was in a good mood and felt physically well.", "Pacient měl dobrou náladu, fyzicky se cítil také dobře.", "Na interně"),
    ("Clinic Communication", "The patient couldn't hear well.", "Pacient špatně slyšel.", "Na interně"),
    ("Clinic Communication", "What is your health condition? / What problems do you have?", "Jaký je váš zdravotní stav? / Jaké máte potíže?", "Na interně"),
    ("Clinic Communication", "Can I examine you?", "Můžu vás vyšetřit?", "Na interně"),
    ("Clinic Communication", "I will examine your breathing / lungs. I will palpate your abdomen.", "Vyšetřím vám dýchání / plíce. Prohmatám vám břicho.", "Na interně"),

    # =========================================================================
    # 5. ORGANS & EXAM METHODS
    # =========================================================================
    ("Organs & Exam", "Palpation (exam method using touch)", "Pohmat (palpace) – vyšetřovací metoda, která používá hmat.", ""),
    ("Organs & Exam", "Auscultation (listening to sounds of organs)", "Poslech (auskultace) – posloucháme zvuky některých orgánů.", ""),
    ("Organs & Exam", "Percussion (tapping on parts of the patient's body)", "Poklep (perkuse) – klepeme na části těla pacienta.", ""),
    ("Organs & Exam", "Inspection (examining the patient visually)", "Pohled (inspekce) – vyšetření pacienta zrakem.", ""),
    ("Organs & Exam", "Urinary bladder", "močový měchýř (m.)", ""),
    ("Organs & Exam", "Uterus", "děloha (f.)", ""),
    ("Organs & Exam", "Large intestine", "tlusté střevo", ""),
    ("Organs & Exam", "Small intestine", "tenké střevo", ""),
    ("Organs & Exam", "Ovary / Ovaries", "vaječník (m.) / vaječníky (pl.)", ""),
    ("Organs & Exam", "Kidney / Kidneys", "ledvina / ledviny (pl.)", ""),
    ("Organs & Exam", "Liver", "játra (pl.)", ""),
    ("Organs & Exam", "Gall bladder", "žlučník (m.)", ""),
    ("Organs & Exam", "Pancreas", "slinivka břišní", ""),
    ("Organs & Exam", "Skin", "kůže / pokožka", ""),
    ("Organs & Exam", "Jaundice / Jaundiced", "žloutenka / žlutý", ""),
    ("Organs & Exam", "Gallstone / Gallstones", "žlučový kámen / žlučníkové kameny", ""),

    # =========================================================================
    # 6. TIME EXPRESSIONS, MONTHS & SEASONS
    # =========================================================================
    # Seasons
    ("Time, Months & Seasons", "in spring", "na jaře", "na + locative (jaro → na jaře)"),
    ("Time, Months & Seasons", "in summer", "v létě", "v + locative (léto → v létě)"),
    ("Time, Months & Seasons", "in autumn", "na podzim", "na + accusative (podzim → na podzim)"),
    ("Time, Months & Seasons", "in winter", "v zimě", "v + locative (zima → v zimě)"),

    # All 12 Months (Nom + v + Loc)
    ("Time, Months & Seasons", "January / in January", "leden / v lednu", "v + locative"),
    ("Time, Months & Seasons", "February / in February", "únor / v únoru", "v + locative"),
    ("Time, Months & Seasons", "March / in March", "březen / v březnu", "v + locative"),
    ("Time, Months & Seasons", "April / in April", "duben / v dubnu", "v + locative"),
    ("Time, Months & Seasons", "May / in May", "květen / v květnu", "v + locative"),
    ("Time, Months & Seasons", "June / in June", "červen / v červnu", "v + locative"),
    ("Time, Months & Seasons", "July / in July", "červenec / v červenci", "v + locative"),
    ("Time, Months & Seasons", "August / in August", "srpen / v srpnu", "v + locative"),
    ("Time, Months & Seasons", "September / in September", "září / v září", "v + locative (neuter -í stays -í)"),
    ("Time, Months & Seasons", "October / in October", "říjen / v říjnu", "v + locative"),
    ("Time, Months & Seasons", "November / in November", "listopad / v listopadu", "v + locative"),
    ("Time, Months & Seasons", "December / in December", "prosinec / v prosinci", "v + locative (soft -ec → -ci)"),

    # Days & Kdy? (v + acc, o + loc, za + acc, před + instr)
    ("Time, Months & Seasons", "at 1 o'clock / at 2 o'clock / at 5 o'clock", "v jednu hodinu / ve dvě hodiny / v pět hodin", "v + acc (1–4) vs genitive plural (5+)"),
    ("Time, Months & Seasons", "on Saturday / on Sunday", "v sobotu / v neděli", "v + accusative"),
    ("Time, Months & Seasons", "Tuesday / on Tuesday", "úterý / v úterý", "v + accusative"),
    ("Time, Months & Seasons", "over the weekend / during the break / during the holidays", "o víkendu / o přestávce / o prázdninách", "o + locative"),
    ("Time, Months & Seasons", "in one hour / in 2 hours / in 5 hours", "za jednu hodinu / za dvě hodiny / za pět hodin", "za + accusative (gen. pl. for 5+)"),
    ("Time, Months & Seasons", "in one week (month, year)", "za týden (za měsíc, za rok)", "za + accusative"),
    ("Time, Months & Seasons", "in two weeks (months, years) / in a while", "za dva týdny (měsíce, roky) / za chvíli", "za + accusative"),
    ("Time, Months & Seasons", "an hour ago / a week ago / a month ago / a year ago", "před hodinou / před týdnem / před měsícem / před rokem", "před + instrumental"),
    ("Time, Months & Seasons", "2 / 3 / 4 / 5 years ago", "před dvěma lety (roky) / před třemi lety / před čtyřmi lety / před pěti lety", "před + instrumental"),
    ("Time, Months & Seasons", "2 days (weeks, months, hours, minutes) ago", "před dvěma dny (týdny, měsíci, hodinami, minutami)", "před + instrumental"),

    # Times of day & relative time (Time Expressions p. 2)
    ("Time, Months & Seasons", "in the morning / before noon / at noon / in the afternoon", "ráno / dopoledne / v poledne / odpoledne", ""),
    ("Time, Months & Seasons", "in the evening / at night / at midnight / during the day", "večer / v noci / o půlnoci / ve dne (během dne)", ""),
    ("Time, Months & Seasons", "today / this morning, afternoon, evening / tonight", "dnes (dneska) / dnes ráno, odpoledne, večer / dnes v noci, dnes večer", ""),
    ("Time, Months & Seasons", "this year (week, month)", "tento rok (týden, měsíc) / letos (this year)", ""),
    ("Time, Months & Seasons", "this Friday / this Saturday / this Monday", "tento pátek / tuto sobotu / toto pondělí", ""),
    ("Time, Months & Seasons", "now / at present, currently", "teď, nyní / v současnosti, v současné době", ""),
    ("Time, Months & Seasons", "last year (week, month) / last Saturday (Sunday)", "minulý rok (týden, měsíc) / minulou sobotu (neděli)", "loni / vloni = last year"),
    ("Time, Months & Seasons", "last time / in the past", "minule / v minulosti", ""),
    ("Time, Months & Seasons", "yesterday / the day before yesterday", "včera / předevčírem", ""),
    ("Time, Months & Seasons", "a long time ago / recently", "dávno / nedávno", ""),
    ("Time, Months & Seasons", "(for the) first time / (for the) last time", "poprvé / naposledy", ""),
    ("Time, Months & Seasons", "tomorrow / the day after tomorrow", "zítra / pozítří", ""),
    ("Time, Months & Seasons", "next year (week, month) / next Saturday (Sunday) / next time", "příští rok (týden, měsíc) / příští sobotu (neděli) / příště", ""),
    ("Time, Months & Seasons", "immediately, at once / suddenly / gradually", "hned / náhle, najednou / postupně", ""),
    ("Time, Months & Seasons", "soon, early / late / in time", "brzy (brzo) / pozdě / včas", ""),

    # Jak dlouho? & Jak často?
    ("Time, Months & Seasons", "from Wednesday till Sunday / from six till seven", "od středy do neděle / od šesti do sedmi", "od + genitive – do + genitive"),
    ("Time, Months & Seasons", "since (from) yesterday / since (from) tomorrow", "od včerejška / od zítřka", "od + genitive"),
    ("Time, Months & Seasons", "for 1 hour / for 2 hours / for 2 days (weeks, months, years)", "jednu hodinu / dvě hodiny / dva dny (týdny, měsíce, roky)", "accusative of duration"),
    ("Time, Months & Seasons", "the whole day (the whole Saturday) / all the time / for a while", "celý den (celou sobotu) / pořád / chvíli", ""),
    ("Time, Months & Seasons", "every hour (Saturday, Sunday) / every day (week, month, year)", "každou hodinu (sobotu, neděli) / každý den (týden, měsíc, rok)", "accusative"),
    ("Time, Months & Seasons", "every time, always / always", "pokaždé / vždycky (vždy)", ""),
    ("Time, Months & Seasons", "once a day (week, month, year)", "jednou za den (týden, měsíc, rok)", ""),
    ("Time, Months & Seasons", "twice (three times, four times) per hour", "dvakrát (třikrát, čtyřikrát) za hodinu", ""),
    ("Time, Months & Seasons", "many times / frequently, many times / often / mostly", "mockrát (mnohokrát) / mnohdy / často / většinou", ""),
    ("Time, Months & Seasons", "sometimes, ever / never / regularly", "někdy / nikdy / pravidelně", ""),
    ("Time, Months & Seasons", "from time to time / occasionally / rarely, hardly ever", "občas / příležitostně / málokdy (zřídka)", ""),

    # =========================================================================
    # 7. GRAMMAR CASES & TRAPS (Acc, Loc, Gen, Ins + při + loc)
    # =========================================================================
    ("Grammar Cases", "ACCUSATIVE triggers in medical Czech (direct object & duration)", "cítit + acc (cítím únavu), mít + acc (mám vysokou horečku), v + day/time (v sobotu, v jednu hodinu), za + time (za týden), duration (celý den, dva dny)", "Fem -a → -u (horečka → horečku), -e → -i (bolest/stolice → stolici)"),
    ("Grammar Cases", "LOCATIVE triggers in medical Czech (static place / time / topic)", "v + place/month/state (v klidu, v lednu, v bezvědomí, ve stolici), na + body part (na hrudníku, na jaře), při + activity (při chůzi), po + after (po jídle, po operaci), o + time (o víkendu)", "Never used without a preposition! Masc/Neut often -u/-e/-ě; Fem -e/-i"),
    ("Grammar Cases", "GENITIVE triggers in medical Czech (from, without, during, quantity, negation)", "od–do (od středy do neděle), z (z nosu), kromě (kromě embolie), během (během dne), podle (podle instrukcí), všimnout si / dotknout se + gen (dotknu se krku), kolik + gen (kolik vody), otok nohy / nohou", "Fem -a → -y (středa → středy, noha → nohy); Masc/Neut -a/-u"),
    ("Grammar Cases", "INSTRUMENTAL triggers in medical Czech (with, means, before, suffering)", "před + time/event (před bolestí, před dvěma dny, před pěti lety), s + with (s jídlem, s močením, s menstruací), trpět + instr (trpím nespavostí / nechutenstvím), tool/means (fonendoskopem, otevřenými ústy), nad + body (nad hlavu/hlavou)", "Sg: -em / -ou / -ím; Pl: -y / -ami / -emi"),
    ("Grammar Cases", "TRAP: cítit vs. cítit se (Accusative vs. Nominative/Adverb)", "Cítíte únavu? (cítit + ACCUSATIVE noun) vs. Cítíte se unavený/á? (cítit se + NOMINATIVE adj. or adverb dobře/špatně)", "From Příznaky nemocí key"),
    ("Grammar Cases", "TRAP: trpět (to suffer from) takes which case?", "trpět + INSTRUMENTAL: trpíte nespavostí (insomnia), trpíte nechutenstvím (loss of appetite)", "From Příznaky nemocí key"),
    ("Grammar Cases", "TRAP: otoky (swelling) — 3 case patterns", "Máte oteklé nohy? (Acc. pl.) / Máte otok nohy? (Gen. sg.) / Máte otok(y) nohou? (Gen. pl.)", "From Příznaky nemocí key"),
    ("Grammar Cases", "při + locative: At rest / On exertion / When moving / When exercising", "v klidu / při námaze / při pohybu / při cvičení", "při + locative"),
    ("Grammar Cases", "při + locative: When walking / eating / passing water / in pain", "při chůzi / při jídle / při močení / při bolesti", "při + locative"),
    ("Grammar Cases", "při + locative: When working / breathing / inhaling / exhaling", "při práci / při dýchání / při nádechu / při výdechu", "při + locative"),
    ("Grammar Cases", "při + locative: When sleeping / sitting / relaxing / speaking / swallowing", "při spaní / při sezení / při odpočinku / při mluvení / při polykání", "při + locative"),

    # =========================================================================
    # 8. VOCABULARY
    # =========================================================================
    ("Vocabulary", "to stop, quit, cease vs. to stop (oneself)", "přestat vs. zastavit (se)", ""),
    ("Vocabulary", "to stand vs. to happen", "stát vs. stát se", ""),
    ("Vocabulary", "stool(s)", "stolice", ""),
    ("Vocabulary", "pregnancy / ectopic pregnancy", "těhotenství / mimoděložní těhotenství", ""),
    ("Vocabulary", "malignant", "zhoubný", ""),
    ("Vocabulary", "to fall", "padat (imp. — padám)", ""),
    ("Vocabulary", "to shiver with cold / shivering / chills", "třást se zimou / třesavka / zimnice", ""),
    ("Vocabulary", "bruise", "modřina", ""),
    ("Vocabulary", "weight / to put on weight", "váha / přibrat (na váze)", ""),
    ("Vocabulary", "to be unconscious", "být v bezvědomí", ""),
    ("Vocabulary", "except", "kromě (+ gen.)", ""),
    ("Vocabulary", "cousin (male)", "bratranec", ""),
    ("Vocabulary", "mumps", "příušnice", ""),
    ("Vocabulary", "breast cancer", "rakovina prsu", ""),
    ("Vocabulary", "hernia", "kýla", ""),
    ("Vocabulary", "bleeding", "krvácení", ""),
    ("Vocabulary", "hospital gown", "anděl", "From respiratory exam video"),
    ("Vocabulary", "armpits / collarbones / roof of the mouth / lower eyelids / lap", "podpaží / klíčky / patro / dolní víčka / klín", "From respiratory exam video"),
]

# Deduplicate preserving order (by normalized English + Czech)
seen = set()
CARDS = []
for cat, en, cs, notes in RAW_CARDS:
    key = (en.strip().lower(), cs.strip().lower())
    if key not in seen:
        seen.add(key)
        CARDS.append((cat, en, cs, notes))

# 1. Write Anki TSV (with Anki import header directives)
anki_path = OUT_DIR / "flashcards_anki.tsv"
with anki_path.open("w", encoding="utf-8", newline="") as f:
    f.write("#separator:tab\n")
    f.write("#html:true\n")
    f.write("#tags column:3\n")
    for cat, en, cs, notes in CARDS:
        tag = cat.lower().replace(" & ", "_").replace(", ", "_").replace(" ", "_")
        back = html.escape(cs)
        if notes:
            back += f"<br><small><i>{html.escape(notes)}</i></small>"
        front = html.escape(en)
        f.write(f"{front}\t{back}\t{tag}\n")

# 2. Write Quizlet TSV (plain text, Term = English, Definition = Czech + optional note)
quizlet_path = OUT_DIR / "flashcards_quizlet.txt"
with quizlet_path.open("w", encoding="utf-8", newline="") as f:
    for cat, en, cs, notes in CARDS:
        defn = f"{cs} ({notes})" if notes else cs
        f.write(f"{en}\t{defn}\n")

# 3. Write clean CSV
csv_path = OUT_DIR / "flashcards.csv"
with csv_path.open("w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Category", "English", "Czech", "Notes"])
    writer.writerows(CARDS)

# 4. Write interactive offline HTML flashcard viewer
cards_json = json.dumps(
    [
        {"id": i + 1, "category": cat, "en": en, "cs": cs, "notes": notes}
        for i, (cat, en, cs, notes) in enumerate(CARDS)
    ],
    ensure_ascii=False,
)

html_template = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Medical Czech Credit Exam Flashcards ({len(CARDS)} cards)</title>
  <style>
    :root {{
      --bg: #0f172a;
      --surface: #1e293b;
      --surface-2: #334155;
      --text: #f8fafc;
      --muted: #94a3b8;
      --accent: #38bdf8;
      --good: #22c55e;
      --again: #f59e0b;
      --border: rgba(148, 163, 184, 0.2);
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      align-items: center;
      padding: 24px 16px 40px;
    }}
    header {{
      width: 100%;
      max-width: 780px;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      margin-bottom: 18px;
    }}
    h1 {{
      font-size: 1.35rem;
      margin: 0;
      font-weight: 700;
    }}
    .stats {{
      color: var(--muted);
      font-size: 0.9rem;
    }}
    .controls {{
      width: 100%;
      max-width: 780px;
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin-bottom: 18px;
      align-items: center;
    }}
    select, button {{
      background: var(--surface);
      color: var(--text);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 8px 12px;
      font-size: 0.9rem;
      cursor: pointer;
      transition: background 0.15s, border-color 0.15s, transform 0.05s;
    }}
    button:hover, select:hover {{
      background: var(--surface-2);
      border-color: var(--accent);
    }}
    button:active {{ transform: scale(0.98); }}
    button.active {{
      background: rgba(56, 189, 248, 0.18);
      border-color: var(--accent);
      color: var(--accent);
    }}
    .card-wrap {{
      width: 100%;
      max-width: 780px;
      perspective: 1200px;
      margin-bottom: 18px;
    }}
    .card {{
      width: 100%;
      min-height: 310px;
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 18px;
      padding: 28px 32px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      cursor: pointer;
      box-shadow: 0 18px 40px rgba(0, 0, 0, 0.35);
      user-select: text;
    }}
    .card-top {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 0.82rem;
      color: var(--muted);
      text-transform: uppercase;
      letter-spacing: 0.05em;
    }}
    .badge {{
      background: rgba(56, 189, 248, 0.14);
      color: var(--accent);
      padding: 4px 10px;
      border-radius: 999px;
      font-weight: 600;
    }}
    .card-body {{
      text-align: center;
      padding: 24px 8px;
    }}
    .prompt {{
      font-size: 1.5rem;
      line-height: 1.4;
      font-weight: 600;
      margin: 0;
    }}
    .notes {{
      margin-top: 14px;
      font-size: 0.95rem;
      color: var(--muted);
      font-style: italic;
    }}
    .card-bottom {{
      text-align: center;
      font-size: 0.82rem;
      color: var(--muted);
    }}
    .actions {{
      width: 100%;
      max-width: 780px;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      gap: 10px;
      align-items: center;
    }}
    .nav-group, .grade-group {{
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
    }}
    .btn-good {{ border-color: rgba(34, 197, 94, 0.45); color: #86efac; }}
    .btn-good:hover {{ background: rgba(34, 197, 94, 0.18); border-color: var(--good); }}
    .btn-again {{ border-color: rgba(245, 158, 11, 0.45); color: #fcd34d; }}
    .btn-again:hover {{ background: rgba(245, 158, 11, 0.18); border-color: var(--again); }}
    .progress-bar {{
      width: 100%;
      max-width: 780px;
      height: 6px;
      background: var(--surface);
      border-radius: 999px;
      overflow: hidden;
      margin-bottom: 18px;
    }}
    .progress-fill {{
      height: 100%;
      background: var(--accent);
      width: 0%;
      transition: width 0.2s ease;
    }}
    .shortcuts {{
      margin-top: 22px;
      color: var(--muted);
      font-size: 0.82rem;
      text-align: center;
    }}
    kbd {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 5px;
      padding: 2px 6px;
      font-family: monospace;
      font-size: 0.8rem;
    }}
    .search-input {{
      flex: 1;
      min-width: 160px;
      background: var(--surface);
      color: var(--text);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 8px 12px;
      font-size: 0.9rem;
    }}
  </style>
</head>
<body>
  <header>
    <h1>Medical Czech Credit Exam Flashcards</h1>
    <div class="stats" id="stats"></div>
  </header>

  <div class="controls">
    <select id="categoryFilter">
      <option value="ALL">All Categories</option>
    </select>
    <input class="search-input" id="searchInput" type="text" placeholder="Filter cards..." />
    <button id="swapBtn" title="Switch front/back language">EN → CS</button>
    <button id="shuffleBtn">Shuffle</button>
    <button id="reviewOnlyBtn">Review Missed Only (0)</button>
    <button id="resetProgressBtn">Reset Progress</button>
  </div>

  <div class="progress-bar"><div class="progress-fill" id="progressFill"></div></div>

  <div class="card-wrap">
    <div class="card" id="card">
      <div class="card-top">
        <span class="badge" id="cardCategory"></span>
        <span id="cardSide"></span>
      </div>
      <div class="card-body">
        <p class="prompt" id="cardPrompt"></p>
        <div class="notes" id="cardNotes"></div>
      </div>
      <div class="card-bottom" id="cardHint">Click card or press Space to flip</div>
    </div>
  </div>

  <div class="actions">
    <div class="nav-group">
      <button id="prevBtn">← Prev</button>
      <button id="flipBtn">Flip</button>
      <button id="nextBtn">Next →</button>
    </div>
    <div class="grade-group">
      <button class="btn-again" id="againBtn">Needs Review (1)</button>
      <button class="btn-good" id="knownBtn">Got It (2)</button>
    </div>
  </div>

  <div class="shortcuts">
    Shortcuts: <kbd>Space</kbd> Flip · <kbd>←</kbd> / <kbd>→</kbd> Navigate · <kbd>1</kbd> Needs Review · <kbd>2</kbd> Got It · <kbd>S</kbd> Shuffle
  </div>

  <script>
    const ALL_CARDS = {cards_json};
    const STORAGE_KEY = "med_czech_flashcards_v2";

    let saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || '{{"known":[],"missed":[]}}');
    let knownSet = new Set(saved.known || []);
    let missedSet = new Set(saved.missed || []);

    let deck = [...ALL_CARDS];
    let index = 0;
    let flipped = false;
    let csFirst = false;
    let reviewOnly = false;

    const categoryFilter = document.getElementById("categoryFilter");
    const searchInput = document.getElementById("searchInput");
    const swapBtn = document.getElementById("swapBtn");
    const shuffleBtn = document.getElementById("shuffleBtn");
    const reviewOnlyBtn = document.getElementById("reviewOnlyBtn");
    const resetProgressBtn = document.getElementById("resetProgressBtn");

    const categories = [...new Set(ALL_CARDS.map(c => c.category))];
    for (const cat of categories) {{
      const opt = document.createElement("option");
      opt.value = cat;
      opt.textContent = `${{cat}} (${{ALL_CARDS.filter(c => c.category === cat).length}})`;
      categoryFilter.appendChild(opt);
    }}

    function saveState() {{
      localStorage.setItem(STORAGE_KEY, JSON.stringify({{
        known: [...knownSet],
        missed: [...missedSet]
      }}));
    }}

    function rebuildDeck(preserveOrder = false) {{
      const cat = categoryFilter.value;
      const q = searchInput.value.trim().toLowerCase();
      let filtered = ALL_CARDS.filter(c => {{
        if (cat !== "ALL" && c.category !== cat) return false;
        if (reviewOnly && !missedSet.has(c.id)) return false;
        if (q && !(c.en.toLowerCase().includes(q) || c.cs.toLowerCase().includes(q) || c.notes.toLowerCase().includes(q))) return false;
        return true;
      }});
      if (!preserveOrder) {{
        deck = filtered;
      }} else {{
        const ids = new Set(filtered.map(c => c.id));
        deck = deck.filter(c => ids.has(c.id));
      }}
      index = Math.min(index, Math.max(0, deck.length - 1));
      flipped = false;
      render();
    }}

    function shuffleDeck() {{
      for (let i = deck.length - 1; i > 0; i--) {{
        const j = Math.floor(Math.random() * (i + 1));
        [deck[i], deck[j]] = [deck[j], deck[i]];
      }}
      index = 0;
      flipped = false;
      render();
    }}

    function render() {{
      reviewOnlyBtn.textContent = `Review Missed Only (${{missedSet.size}})`;
      reviewOnlyBtn.classList.toggle("active", reviewOnly);
      swapBtn.textContent = csFirst ? "CS → EN" : "EN → CS";

      const total = deck.length;
      document.getElementById("stats").textContent =
        total === 0
          ? "0 cards match"
          : `Card ${{index + 1}} / ${{total}} · Known: ${{knownSet.size}} / ${{ALL_CARDS.length}}`;

      const pct = total === 0 ? 0 : ((index + 1) / total) * 100;
      document.getElementById("progressFill").style.width = `${{pct}}%`;

      const cardCategory = document.getElementById("cardCategory");
      const cardSide = document.getElementById("cardSide");
      const cardPrompt = document.getElementById("cardPrompt");
      const cardNotes = document.getElementById("cardNotes");

      if (total === 0) {{
        cardCategory.textContent = "Empty";
        cardSide.textContent = "";
        cardPrompt.textContent = "No flashcards match the current filter.";
        cardNotes.textContent = "";
        return;
      }}

      const card = deck[index];
      const showCzech = csFirst ? !flipped : flipped;
      const statusTag = knownSet.has(card.id) ? " · ✓ Known" : missedSet.has(card.id) ? " · ↻ Review" : "";

      cardCategory.textContent = card.category + statusTag;
      cardSide.textContent = showCzech ? "CZECH (BACK)" : "ENGLISH (FRONT)";
      if (csFirst) {{
        cardSide.textContent = showCzech ? "CZECH (FRONT)" : "ENGLISH (BACK)";
      }}
      cardPrompt.textContent = showCzech ? card.cs : card.en;
      cardNotes.textContent = flipped && card.notes ? card.notes : "";
    }}

    function flip() {{
      if (deck.length === 0) return;
      flipped = !flipped;
      render();
    }}

    function next() {{
      if (deck.length === 0) return;
      index = (index + 1) % deck.length;
      flipped = false;
      render();
    }}

    function prev() {{
      if (deck.length === 0) return;
      index = (index - 1 + deck.length) % deck.length;
      flipped = false;
      render();
    }}

    function markKnown() {{
      if (deck.length === 0) return;
      const id = deck[index].id;
      knownSet.add(id);
      missedSet.delete(id);
      saveState();
      if (reviewOnly) rebuildDeck(true);
      else next();
    }}

    function markMissed() {{
      if (deck.length === 0) return;
      const id = deck[index].id;
      missedSet.add(id);
      knownSet.delete(id);
      saveState();
      next();
    }}

    document.getElementById("card").addEventListener("click", flip);
    document.getElementById("flipBtn").addEventListener("click", flip);
    document.getElementById("nextBtn").addEventListener("click", next);
    document.getElementById("prevBtn").addEventListener("click", prev);
    document.getElementById("knownBtn").addEventListener("click", markKnown);
    document.getElementById("againBtn").addEventListener("click", markMissed);
    shuffleBtn.addEventListener("click", shuffleDeck);
    swapBtn.addEventListener("click", () => {{ csFirst = !csFirst; flipped = false; render(); }});
    reviewOnlyBtn.addEventListener("click", () => {{ reviewOnly = !reviewOnly; rebuildDeck(); }});
    resetProgressBtn.addEventListener("click", () => {{
      knownSet.clear();
      missedSet.clear();
      reviewOnly = false;
      saveState();
      rebuildDeck();
    }});
    categoryFilter.addEventListener("change", () => rebuildDeck());
    searchInput.addEventListener("input", () => rebuildDeck());

    document.addEventListener("keydown", (e) => {{
      if (document.activeElement === searchInput) return;
      if (e.code === "Space" || e.code === "Enter") {{ e.preventDefault(); flip(); }}
      else if (e.code === "ArrowRight") next();
      else if (e.code === "ArrowLeft") prev();
      else if (e.key === "1") markMissed();
      else if (e.key === "2") markKnown();
      else if (e.key.toLowerCase() === "s") shuffleDeck();
    }});

    render();
  </script>
</body>
</html>
"""

html_path = OUT_DIR / "flashcards.html"
html_path.write_text(html_template, encoding="utf-8")

index_path = OUT_DIR / "index.html"
index_path.write_text(html_template, encoding="utf-8")

print(f"Generated {len(CARDS)} flashcards in {OUT_DIR}")
for cat in dict.fromkeys(c[0] for c in CARDS):
    count = sum(1 for c in CARDS if c[0] == cat)
    print(f"  - {cat}: {count}")
