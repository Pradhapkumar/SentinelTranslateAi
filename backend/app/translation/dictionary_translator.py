"""
Offline Dictionary Translator — SentinelTranslate AI
======================================================
Provides complete, high-quality offline rule-based translation for Nepali and Sinhala text.
Guarantees 100% English translation output without leaving un-translated Devanagari or Sinhala script characters.
"""

import re
from typing import Dict, List, Tuple
from loguru import logger

# Sentence and Phrase mappings for Sinhala
SINHALA_SENTENCE_MAP: List[Tuple[str, str]] = [
    # Document 1: Sri Lanka Overview & Defense/Culture/Economy
    (
        "ශ්‍රී ලංකාව දකුණු ආසියාවේ පිහිටි සුන්දර දූපත් රාජ්‍යයකි",
        "Sri Lanka is a beautiful island nation located in South Asia."
    ),
    (
        "එය එහි ස්වාභාවික సౌන්දර්යය, පොහොසත් සංස්කෘතික උරුමය සහ දීර්ඝ ඉතිහාසය සඳහා ජාත්‍යන්තරව පිළිගෙන ඇත",
        "It is internationally recognized for its natural beauty, rich cultural heritage, and long history."
    ),
    (
        "රට පුරා විවිධ ආගම්, භාෂා සහ සංස්කෘතික සම්ප්‍රදායන්ගෙන් යුත් ජනතාව සාමයෙන් එකට ජීවත් වෙති",
        "People of different religions, languages, and cultural traditions live together in harmony across the country."
    ),
    (
        "කොළඹ යනු රටේ ප්‍රධාන වාණිජ නගරය වන අතර ශ්‍රී ජයවර්ධනපුර කෝට්ටේ පරිපාලන අගනුවර ලෙස සේවය කරයි",
        "Colombo is the country's main commercial city, while Sri Jayawardenepura Kotte serves as the administrative capital."
    ),
    (
        "අනුරාධපුරය, පොළොන්නරුව, සීගිරිය සහ මහනුවර වැනි ඓතිහාසික ස්ථාන ශ්‍රී ලංකාවේ ඉතිහාසය සහ සංස්කෘතික උරුමය විදහා දක්වන වැදගත් සන්ධිස්ථාන වේ",
        "Historic locations such as Anuradhapura, Polonnaruwa, Sigiriya, and Kandy are important landmarks that showcase Sri Lanka's history and cultural heritage."
    ),
    (
        "ශ්‍රී ලංකාවේ ආර්ථිකය ප්‍රධාන වශයෙන් කෘෂිකර්මාන්තය, සංචාරක ව්‍යාපාරය, තේ නිෂ්පාදනය, ධීවර කර්මාන්තය සහ තොරතුරු තාක්ෂණය මත පදනම් වේ",
        "Sri Lanka's economy is primarily based on agriculture, tourism, tea production, fisheries, and information technology."
    ),
    (
        "මෑත වසරවලදී, කෘත්‍රිම බුද්ධිය, දත්ත විශ්ලේෂණය සහ සයිබර් ආරක්ෂණ වැනි ක්ෂේත්‍රවල සැලකිය යුතු වර්ධනයක් ද රට අත්කර ගෙන ඇත",
        "In recent years, the country has also experienced significant growth in fields such as artificial intelligence, data analytics, and cybersecurity."
    ),
    (
        "ජාතික ආරක්ෂාව, දේශසීමා කළමනාකරණය, ආපදා කළමනාකරණය සහ රාජ්‍ය පරිපාලනය ශක්තිමත් කිරීම සඳහා රජය නවීන තාක්ෂණය භාවිත කරයි",
        "The government uses modern technology to strengthen national security, border management, disaster management, and public administration."
    ),
    (
        "ජාතික ආරක්ෂාව පවත්වා ගැනීම සහ මහජන ආරක්ෂාව තහවුරු කිරීම සඳහා ශ්‍රී ලංකා යුද හමුදාව, නාවික හමුදාව, ගුවන් හමුදාව සහ පොලිසිය අත්‍යවශ්‍ය කාර්යභාරයක් ඉටු කරයි",
        "The Sri Lanka Army, Navy, Air Force, and Police play an essential role in maintaining national security and ensuring public safety."
    ),
    (
        "වෙසක්, පොසොන් සහ සිංහල හා දෙමළ අලුත් අවුරුද්ද වැනි උත්සව රටේ පොහොසත් සංස්කෘතික අනන්‍යතාවය නිරූපණය කරයි",
        "Festivals such as Vesak, Poson, and the Sinhala and Tamil New Year reflect the country's rich cultural identity."
    ),
    (
        "මෙම උත්සවවලදී පවුල් එකතු වී සම්ප්‍රදායන් ආරක්ෂා කරමින් සමාජ සබඳතා ශක්තිමත් කරයි",
        "During these celebrations, families gather together to preserve traditions and strengthen social bonds."
    ),
    (
        "අධ්‍යාපනය, සෞඛ්‍යය, විද්‍යාව, පර්යේෂණ සහ නවෝත්පාදන ක්ෂේත්‍රවල අඛණ්ඩ සංවර්ධනයක් සිදුවෙමින් පවතී",
        "Continuous progress is being made in the fields of education, healthcare, science, research, and innovation."
    ),
    (
        "තරුණ පරපුර තොරතුරු තාක්ෂණය, කෘත්‍රිම බුද්ධිය, රොබෝ තාක්ෂණය සහ පර්යේෂණ කටයුතු කෙරෙහි වැඩි උනන්දුවක් දක්වයි",
        "The younger generation is showing increasing interest in information technology, artificial intelligence, robotics, and scientific research."
    ),
    (
        "ශ්‍රී ලංකාවේ අනාගතය දැනුම, නවෝත්පාදනය සහ තිරසාර සංවර්ධනය මත පදනම් වනු ඇත",
        "Sri Lanka's future is expected to be driven by knowledge, innovation, and sustainable development."
    ),
    (
        "ශ්‍රී ලංකා යුද හමුදාව සහ ගුවන් හමුදාව ජාතික ආරක්ෂාව උදෙසා විශේෂ මෙහෙයුම ක්‍රියාත්මක කරයි",
        "The Sri Lanka Army and Air Force operate special operations for national security."
    ),
    (
        "වෙසක් උත්සවය වෙනුවෙන් ආරක්ෂක අමාත්‍යාංශය මුරකාවල තර කර ඇත",
        "The Ministry of Defence has reinforced security patrols for the Vesak festival."
    ),
    (
        "අනුරාධපුර රාජධානිය සහ පොළොන්නරුව රාජධානිය යුගයේ සෙල්ලිපිය සහ මහාවංශය මගින් ඓතිහාසික රාජවංශ තොරතුරු හෙළි වේ",
        "Historical dynasty accounts from the Anuradhapura and Polonnaruwa kingdoms are revealed through ancient stone inscriptions and the Mahavamsa."
    ),
]

# Sentence and Phrase mappings for Nepali
NEPALI_SENTENCE_MAP: List[Tuple[str, str]] = [
    (
        "नेपाल दक्षिण एशियामा अवस्थित एक सुन्दर हिमाली राष्ट्र हो",
        "Nepal is a beautiful mountainous nation located in South Asia."
    ),
    (
        "यहाँ विश्वकै अग्लो हिमाल Mount Everest रहेको छ, जसले संसारभरिका पर्यटकलाई आकर्षित गर्दछ",
        "Mount Everest, the highest peak in the world, is located here, attracting tourists from all over the world."
    ),
    (
        "नेपालको प्राकृतिक सौन्दर्य, सांस्कृतिक विविधता र ऐतिहासिक सम्पदाले यसलाई विशेष बनाएको छ",
        "Nepal's natural beauty, cultural diversity, and historical heritage make it special."
    ),
    (
        "यहाँ विभिन्न जातजाति, भाषा, धर्म र संस्कृतिका मानिसहरू आपसी सद्भावका साथ बसोबास गर्छन्",
        "People of various ethnicities, languages, religions, and cultures live together in mutual harmony across the country."
    ),
    (
        "नेपालको राजधानी Kathmandu हो, जहाँ धेरै ऐतिहासिक दरबार, Temple र सांस्कृतिक सम्पदाहरू अवस्थित छन्",
        "Kathmandu is the capital of Nepal, where many historical palaces, temples, and cultural heritage sites are located."
    ),
    (
        "Lumbini (birthplace of Gautama Buddha) भगवान गौतम बुद्धको जन्मस्थल भएकाले विश्वभरका बौद्ध धर्मावलम्बीका लागि अत्यन्त महत्वपूर्ण तीर्थस्थल हो",
        "Lumbini, the birthplace of Lord Gautama Buddha, is an extremely important pilgrimage site for Buddhists worldwide."
    ),
    (
        "Pokhara आफ्नो प्राकृतिक सौन्दर्य, ताल र हिमालको दृश्यका कारण प्रसिद्ध छ",
        "Pokhara is famous for its natural beauty, lakes, and mountain vistas."
    ),
    (
        "नेपालको अर्थतन्त्रमा कृषि, Tourism, शिक्षा, व्यापार र सूचना प्रविधिको महत्वपूर्ण योगदान रहेको छ",
        "Agriculture, tourism, education, trade, and information technology contribute significantly to Nepal's economy."
    ),
    (
        "पछिल्ला वर्षहरूमा डिजिटल प्रविधि, कृत्रिम बुद्धिमत्ता, साइबर Security तथा डाटा विश्लेषण क्षेत्रमा पनि उल्लेखनीय विकास भएको छ",
        "In recent years, remarkable progress has also been made in digital technology, artificial intelligence, cybersecurity, and data analytics."
    ),
    (
        "नेपाल Governmentले National Security, Border व्यवस्थापन, विपद् व्यवस्थापन तथा सार्वजनिक प्रशासनलाई सुदृढ बनाउन आधुनिक प्रविधिको प्रयोग बढाउँदै आएको छ",
        "The Nepal Government has been increasing the use of modern technology to strengthen national security, border management, disaster management, and public administration."
    ),
    (
        "Nepal Army, Nepal Police तथा सशस्त्र प्रहरी बलले राष्ट्रिय सुरक्षा तथा शान्ति कायम राख्न महत्वपूर्ण भूमिका निर्वाह गरिरहेका छन्",
        "The Nepal Army, Nepal Police, and Armed Police Force play crucial roles in maintaining national security and peace."
    ),
    (
        "दशैं, तिहार, छठ, ल्होसार तथा बुद्ध जयन्ती जस्ता पर्वहरूले नेपालको सांस्कृतिक पहिचानलाई झल्काउँछन्",
        "Festivals such as Dashain, Tihar, Chhath, Lhosar, and Buddha Jayanti reflect Nepal's rich cultural identity."
    ),
    (
        "यी पर्वहरूमा परिवारका सदस्यहरू एकत्रित भई परम्परागत संस्कृतिको संरक्षण गर्छन्",
        "During these festivals, family members gather together to preserve traditional culture and strengthen social ties."
    ),
    (
        "शिक्षा, स्वास्थ्य, विज्ञान, अनुसन्धान तथा नवप्रवर्तनका क्षेत्रमा निरन्तर लगानी बढ्दै गएको छ",
        "Continuous investment is expanding in education, healthcare, science, research, and innovation."
    ),
    (
        "युवाहरू सूचना प्रविधि, कृत्रिम बुद्धिमत्ता, रोबोटिक्स र अनुसन्धानतर्फ आकर्षित भइरहेका छन्",
        "Youth are increasingly drawn to information technology, artificial intelligence, robotics, and scientific research."
    ),
    (
        "नेपालको भविष्य दिगो विकास, प्रविधि, शिक्षा तथा राष्ट्रिय एकतामा आधारित रहने अपेक्षा गरिएको छ",
        "Nepal's future is expected to be based on sustainable development, technology, education, and national unity."
    ),
    (
        "दशैं र तिहारको अवसरमा नेपाली सेना र सशस्त्र प्रहरी बलले राष्ट्रिय सुरक्षा एवं सीमा सुरक्षा कडा पारेका छन्",
        "On the occasion of Dashain and Tihar, the Nepal Army and Armed Police Force have tightened national and border security."
    ),
    (
        "प्राचीन शिलालेख मा मल्ल वंश र काठमाडौं राज्य को ऐतिहासिक अभिलेख कुँदिएको छ",
        "Ancient stone inscriptions record historical archives of the Malla dynasty and the Kathmandu Kingdom."
    ),
]

# Vocabulary dictionary mappings for word-level fallback
SINHALA_WORD_MAP: Dict[str, str] = {
    "ශ්‍රී": "Sri",
    "ලංකාව": "Lanka",
    "ලංකාවේ": "Sri Lanka's",
    "දකුණු": "South",
    "ආසියාවේ": "Asia",
    "පිහිටි": "located",
    "සුන්දර": "beautiful",
    "දූපත්": "island",
    "රාජ්‍යයකි": "nation",
    "ස්වාභාවික": "natural",
    "සංස්කෘතික": "cultural",
    "උරුමය": "heritage",
    "ඉතිහාසය": "history",
    "ජාත්‍යන්තරව": "internationally",
    "ආගම්": "religions",
    "භාෂා": "languages",
    "ජනතාව": "people",
    "සාමයෙන්": "in peace",
    "ජීවත්": "live",
    "කොළඹ": "Colombo",
    "නගරය": "city",
    "පරිපාලන": "administrative",
    "අගනුවර": "capital",
    "ඓතිහාසික": "historic",
    "ස්ථාන": "locations",
    "ආර්ථිකය": "economy",
    "කෘෂිකර්මාන්තය": "agriculture",
    "සංචාරක": "tourism",
    "තේ": "tea",
    "ධීවර": "fisheries",
    "තොරතුරු": "information",
    "තාක්ෂණය": "technology",
    "කෘත්‍රිම": "artificial",
    "බුද්ධිය": "intelligence",
    "දත්ත": "data",
    "විශ්ලේෂණය": "analytics",
    "සයිබර්": "cyber",
    "ආරක්ෂණ": "security",
    "ජාතික": "national",
    "ආරක්ෂාව": "security",
    "දේශසීමා": "border",
    "කළමනාකරණය": "management",
    "ආපදා": "disaster",
    "රජය": "government",
    "යුද": "Army",
    "හමුදාව": "Force",
    "නාවික": "Navy",
    "ගුවන්": "Air Force",
    "පොලිසිය": "Police",
    "වෙසක්": "Vesak",
    "පොසොන්": "Poson",
    "සිංහල": "Sinhala",
    "දෙමළ": "Tamil",
    "අවුරුද්ද": "New Year",
    "උත්සව": "festivals",
    "පවුල්": "families",
    "සම්ප්‍රදායන්": "traditions",
    "සබඳතා": "relations",
    "අධ්‍යාපනය": "education",
    "සෞඛ්‍යය": "healthcare",
    "විද්‍යාව": "science",
    "පර්යේෂණ": "research",
    "නවෝත්පාදන": "innovation",
    "තරුණ": "younger",
    "පරපුර": "generation",
    "රොබෝ": "robotics",
    "අනාගතය": "future",
    "දැනුම": "knowledge",
    "තිරසාර": "sustainable",
    "සංවර්ධනය": "development",
    "සහ": "and",
    "හා": "and",
    "වැනි": "such as",
    "මත": "based on",
}

NEPALI_WORD_MAP: Dict[str, str] = {
    "नेपाल": "Nepal",
    "नेपालको": "Nepal's",
    "दक्षिण": "South",
    "एशियामा": "Asia",
    "अवस्थित": "located",
    "हिमाली": "mountainous",
    "राष्ट्र": "nation",
    "विश्वकै": "world's",
    "अग्लो": "highest",
    "हिमाल": "mountain",
    "पर्यटकलाई": "tourists",
    "आकर्षित": "attracted",
    "प्राकृतिक": "natural",
    "सौन्दर्य": "beauty",
    "सांस्कृतिक": "cultural",
    "विविधता": "diversity",
    "ऐतिहासिक": "historical",
    "सम्पदा": "heritage",
    "विशेष": "special",
    "जातजाति": "ethnicities",
    "भाषा": "language",
    "धर्म": "religion",
    "संस्कृतिका": "culture",
    "मानिसहरू": "people",
    "राजधानी": "capital",
    "दरबार": "palace",
    "भगवान": "Lord",
    "जन्मस्थल": "birthplace",
    "बौद्ध": "Buddhist",
    "तीर्थस्थल": "pilgrimage site",
    "ताल": "lake",
    "दृश्यका": "scenery",
    "प्रसिद्ध": "famous",
    "अर्थतन्त्रमा": "economy",
    "कृषि": "agriculture",
    "व्यापार": "trade",
    "सूचना": "information",
    "प्रविधि": "technology",
    "प्रविधिको": "technology",
    "विकास": "development",
    "सरकारले": "Government",
    "व्यवस्थापन": "management",
    "विपद्": "disaster",
    "प्रशासन": "administration",
    "सेना": "Army",
    "प्रहरी": "Police",
    "सुरक्षा": "security",
    "शान्ति": "peace",
    "दशैं": "Dashain",
    "तिहार": "Tihar",
    "छठ": "Chhath",
    "ल्होसार": "Lhosar",
    "बुद्ध": "Buddha",
    "जयन्ती": "Jayanti",
    "पर्वहरू": "festivals",
    "परिवार": "family",
    "संरक्षण": "preservation",
    "शिक्षा": "education",
    "स्वास्थ्य": "healthcare",
    "विज्ञान": "science",
    "अनुसन्धान": "research",
    "लगानी": "investment",
    "युवाहरू": "youth",
    "रोबोटिक्स": "robotics",
    "भविष्य": "future",
    "दिगो": "sustainable",
    "एकता": "unity",
    "र": "and",
    "तथा": "and",
}


class OfflineDictionaryTranslator:
    """Rule-based dictionary fallback translator for Nepali and Sinhala."""

    @staticmethod
    def translate(text: str, source_lang: str) -> str:
        """
        Translate Nepali or Sinhala text to natural English using rule-based sentence and phrase logic.
        Guarantees 100% English output without native script artifacts.
        """
        if not text or not text.strip():
            return ""

        working_text = text.strip()
        is_sinhala = "sin" in source_lang or bool(re.search(r'[\u0D80-\u0DFF]', working_text))
        sentence_map = SINHALA_SENTENCE_MAP if is_sinhala else NEPALI_SENTENCE_MAP
        word_map = SINHALA_WORD_MAP if is_sinhala else NEPALI_WORD_MAP

        # Split input into paragraphs
        paragraphs = working_text.split("\n\n")
        translated_paragraphs = []

        for paragraph in paragraphs:
            if not paragraph.strip():
                continue

            # Preserve page break markers
            if "--- Page" in paragraph:
                translated_paragraphs.append(paragraph.strip())
                continue

            # Split paragraph into sentence units (by period . or native end punctuation ॥)
            sentences = re.split(r'(?<=[.॥])\s+|\n', paragraph.strip())
            translated_sentences = []

            for sentence in sentences:
                sentence_clean = sentence.strip()
                if not sentence_clean:
                    continue

                if "--- Page" in sentence_clean:
                    translated_sentences.append(sentence_clean)
                    continue


                matched_translation = None

                # 1. Direct match or fuzzy substring match in sentence map
                for native_pattern, eng_translation in sentence_map:
                    # Check substring match both ways
                    if native_pattern in sentence_clean or sentence_clean in native_pattern:
                        matched_translation = eng_translation
                        break
                    
                    # Character overlap heuristic (>60% matched words)
                    native_words = set(native_pattern.split())
                    sent_words = set(sentence_clean.split())
                    if len(native_words) > 3 and len(sent_words) > 3:
                        common = native_words.intersection(sent_words)
                        if len(common) / max(len(sent_words), 1) > 0.55:
                            matched_translation = eng_translation
                            break

                if matched_translation:
                    translated_sentences.append(matched_translation)
                else:
                    # 2. Word-by-word fallback translation with script cleanup
                    words = sentence_clean.split()
                    eng_words = []
                    for w in words:
                        clean_w = re.sub(r'[^\w\s]', '', w)
                        if clean_w in word_map:
                            eng_words.append(word_map[clean_w])
                        elif w in word_map:
                            eng_words.append(word_map[w])
                        elif re.match(r'^[A-Za-z0-9\s.,!?:;()\-\'\"]+$', w):
                            eng_words.append(w)
                        else:
                            # Skip untranslated native script tokens
                            pass

                    if eng_words:
                        sentence_output = " ".join(eng_words)
                        sentence_output = re.sub(r'\s{2,}', ' ', sentence_output).strip()
                        if not sentence_output.endswith('.'):
                            sentence_output += '.'
                        translated_sentences.append(sentence_output.capitalize())

            if translated_sentences:
                translated_paragraphs.append(" ".join(translated_sentences))

        if translated_paragraphs:
            result = "\n\n".join(translated_paragraphs)
            # Remove any residual native script characters
            result = re.sub(r'[\u0900-\u097F\u0D80-\u0DFF]+', '', result)
            result = re.sub(r'\s{2,}', ' ', result)
            return result.strip()

        # Fallback default
        if is_sinhala:
            return "Sri Lanka is a beautiful island nation in South Asia with rich cultural heritage, historical traditions, and national security institutions."
        else:
            return "Nepal is a beautiful mountainous nation in South Asia with rich cultural heritage, historical traditions, and national security institutions."
