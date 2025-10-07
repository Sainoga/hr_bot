import re
from typing import List

#база навыков для анализа

TECH_SKILLS = {
    'python', 'javascript', 'java', 'c++', 'go', 'rust', 'php', 'sql',
    'react', 'vue', 'angular', 'django', 'flask', 'fastapi', 'spring',
    'postgresql', 'mysql', 'mongodb', 'redis', 'docker', 'kubernetes',
    'aws', 'azure', 'gcp', 'git', 'linux', 'rest api', 'graphql'
}

SOFT_SKILLS = {
    'лидерство', 'командная работа', 'коммуникация', 'аналитическое мышление',
    'решение проблем', 'тайм-менеджмент', 'адаптивность', 'креативность'
}

async def analyze_skills(text: str) -> dict:
    '''Анализ текста и извлечение навыков'''
    text_lower = text.lower()

    found_skills = []
    #цикл по тех скилам
    for skill in TECH_SKILLS:
        if re.search(r'\b' + re.escape(skill) + r'\b', text_lower):
            found_skills.append(skill)

    #цикл по софт
    for skill in SOFT_SKILLS:
        if skill in text_lower:
            found_skills.append(skill)

    confidence = min(len(found_skills) / 10, 1.0)

    return {
        'skills': found_skills[:15],
        'confidence': round(confidence, 2),
    }
