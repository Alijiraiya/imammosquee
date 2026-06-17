class SVFCalculator:
    SMIG = 20000

    @classmethod
    def calculate(cls, family_data):
        score = 0
        income = family_data.get('monthly_income', 0)
        
        # 1. Income criteria
        if income < cls.SMIG: score += 40
        elif income < 2 * cls.SMIG: score += 30
        elif income < 3 * cls.SMIG: score += 15
        
        # 2. Dependents criteria (+5 per child)
        score += family_data.get('children_count', 0) * 5
        
        # 3. Social status criteria
        social_status = family_data.get('social_status', '')
        if 'Veuve' in social_status or 'Divorce' in social_status: score += 10
        elif 'Orphelin' in social_status: score += 15

        # 4. Health criteria
        health = family_data.get('health_status', 'Bonne')
        if 'Maladie chronique' in health: score += 10
        elif 'Handicap' in health: score += 15

        # 5. Housing criteria (renter penalty)
        is_renting = family_data.get('is_renting', '')
        if 'Oui' in is_renting: score += 10
        
        # 6. Fairness penalty (reduce score if recently aided)
        if family_data.get('benefit_count', 0) > 0: score -= 5

        # Normalize score to 0-100 range
        return round(min(max(score, 0), 100), 2)

    @staticmethod
    def get_category(score):
        if score >= 80: return "Urgent | عاجل"
        elif score >= 60: return "Vulnérable | هش"
        elif score >= 40: return "Modéré | متوسط"
        return "Faible | أولوية ضعيفة"