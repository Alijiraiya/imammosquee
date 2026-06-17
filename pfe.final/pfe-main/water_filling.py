class WaterFillingDistribution:
    def __init__(self, total_budget, reserve=0.1, min_amt=1000, max_amt=50000):
        # Financial constraints and budget initialization
        self.total_budget = total_budget
        self.reserve = reserve
        self.min_amt = min_amt
        self.max_amt = max_amt
        
        # Calculate net budget after deducting the emergency reserve
        self.net_budget = total_budget * (1 - reserve)

    def calculate(self, families):
        # Validate input data
        if not families:
            return {'success': False, 'message': 'Aucune famille | لا توجد عائلات للقيام بالتوزيع'}
        
        # Prevent calculation on zero or negative budgets
        if self.total_budget <= 0:
            return {'success': False, 'message': 'Le budget doit être supérieur à 0.\nالميزانية يجب أن تكون أكبر من الصفر!'}
            
        # Ensure net budget covers the minimum amount for all families
        required_minimum = self.min_amt * len(families)
        if self.net_budget < required_minimum:
            return {'success': False, 'message': f'Le budget est trop faible pour le nombre de familles.\nالميزانية ضعيفة جداً! (الحد الأدنى لتوزيع المساعدات هو: {required_minimum:,.0f} دج)'}

        # Calculate the total SVF score denominator
        total_svf = sum(f.get('svf_score', 0) for f in families)
        
        # Prevent Division by Zero
        if total_svf == 0:
            return {'success': False, 'message': 'Somme SVF nulle | مجموع النقاط صفر'}

        distributions = []
        
        # Apply proportional allocation with Min/Max bounding
        for f in families:
            raw_amount = self.net_budget * (f.get('svf_score', 0) / total_svf)
            final_amount = max(self.min_amt, min(self.max_amt, raw_amount))
            
            distributions.append({
                'family_id': f['id'],
                'head_name': f['head_name'],
                'svf_score': f.get('svf_score', 0),
                'amount': round(final_amount, 2)
            })

        return {
            'success': True,
            'total_budget': self.total_budget,
            'net_budget': self.net_budget,
            'distributions': distributions
        }