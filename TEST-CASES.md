# Test Cases — 1099 Tax Estimator

## Calculation Verification

### Test Case 1: Single person, $60K/year, CA resident, $5K expenses

**Input:**
- Annual gross: $60,000
- Business expenses: $5,000
- State: CA (9.3%)

**Expected Output:**
- Taxable income: $60,000 - $5,000 = $55,000
- Federal tax: 10% × $11,600 + 12% × ($47,150 - $11,600) + 22% × ($55,000 - $47,150)
  = $1,160 + $4,266 + $1,727 = **$7,153**
- SE income: $55,000 × 0.9235 = $50,792.50
- SE tax: $50,792.50 × 0.153 = **$7,771**
- State tax: $55,000 × 0.093 = **$5,115**
- **Total: $7,153 + $7,771 + $5,115 = $20,039**
- **Quarterly: $20,039 ÷ 4 = $5,010**
- Effective rate: $20,039 / $60,000 = 33.4%

**Verify in App:**
1. Enter gross: 60000 (annual)
2. Enter expenses: 5000
3. Select state: CA
4. Check total ≈ $20,039
5. Check quarterly ≈ $5,010

---

### Test Case 2: Freelancer, $5K/month, TX resident, $2K/month expenses

**Input:**
- Monthly gross: $5,000 ($60,000 annual)
- Monthly expenses: $2,000 ($24,000 annual)
- State: TX (0%, no state tax)

**Expected Output:**
- Taxable income: $60,000 - $24,000 = $36,000
- Federal tax: 10% × $11,600 + 12% × ($36,000 - $11,600)
  = $1,160 + $2,928 = **$4,088**
- SE income: $36,000 × 0.9235 = $33,246
- SE tax: $33,246 × 0.153 = **$5,087**
- State tax: $0
- **Total: $4,088 + $5,087 = $9,175**
- **Quarterly: $9,175 ÷ 4 = $2,294**
- Effective rate: $9,175 / $60,000 = 15.3%

**Verify in App:**
1. Toggle to: Monthly
2. Enter gross: 5000
3. Enter expenses: 2000
4. Select state: TX (0%)
5. Check total ≈ $9,175
6. Check quarterly ≈ $2,294

---

### Test Case 3: High earner, $150K/year, NY resident, $20K expenses

**Input:**
- Annual gross: $150,000
- Business expenses: $20,000
- State: NY (6.85%)

**Expected Output:**
- Taxable income: $150,000 - $20,000 = $130,000
- Federal tax: 10% × $11,600 + 12% × ($47,150 - $11,600) + 22% × ($100,525 - $47,150) + 24% × ($130,000 - $100,525)
  = $1,160 + $4,266 + $11,782.50 + $7,014 = **$24,222.50**
- SE income: $130,000 × 0.9235 = $120,055
- SE tax: $120,055 × 0.153 = **$18,368**
- State tax: $130,000 × 0.0685 = **$8,905**
- **Total: $24,222.50 + $18,368 + $8,905 = $51,495.50**
- **Quarterly: $51,495.50 ÷ 4 = $12,874**
- Effective rate: $51,495.50 / $150,000 = 34.3%

**Verify in App:**
1. Enter gross: 150000 (annual)
2. Enter expenses: 20000
3. Select state: NY
4. Check total ≈ $51,495
5. Check quarterly ≈ $12,874

---

### Test Case 4: Zero income

**Input:**
- Annual gross: $0
- Business expenses: $0
- State: Any

**Expected Output:**
- All taxes: $0
- Quarterly: $0
- Effective rate: 0%

**Verify in App:**
1. Clear all fields
2. All values show $0
3. Effective rate shows 0%

---

### Test Case 5: Custom state rate (flat 5%)

**Input:**
- Annual gross: $50,000
- Business expenses: $10,000
- State: Flat Rate (custom 5%)

**Expected Output:**
- Taxable income: $50,000 - $10,000 = $40,000
- Federal tax: 10% × $11,600 + 12% × ($40,000 - $11,600)
  = $1,160 + $3,408 = **$4,568**
- SE income: $40,000 × 0.9235 = $36,940
- SE tax: $36,940 × 0.153 = **$5,652**
- State tax: $40,000 × 0.05 = **$2,000**
- **Total: $4,568 + $5,652 + $2,000 = $12,220**
- **Quarterly: $12,220 ÷ 4 = $3,055**
- Effective rate: $12,220 / $50,000 = 24.4%

**Verify in App:**
1. Enter gross: 50000
2. Enter expenses: 10000
3. Select state: "Flat Rate..."
4. Enter rate: 5
5. Check total ≈ $12,220
6. Check quarterly ≈ $3,055

---

## Running Tests

### Manual Testing:
1. Open `index.html` in a browser
2. Follow each test case above
3. Values should match (±$1 for rounding)

### Automated Testing:
Create a Jest test suite (future enhancement):
```javascript
describe('Tax Calculations', () => {
  test('Case 1: $60K/year, $5K expenses, CA', () => {
    expect(calculateTotal(60000, 5000, 0.093)).toBe(20039);
  });
  // ... more tests
});
```

---

## Known Edge Cases

1. **Very high income** (>$609,350):
   - 37% bracket applies — verify federal tax calculation

2. **Negative expenses** (user clears field):
   - App defaults to $0 — OK

3. **State dropdown + custom rate**:
   - If user selects "Flat Rate..." and enters number, custom rate wins
   - If user selects a state, state rate overrides custom

4. **Monthly toggle**:
   - Monthly input multiplies by 12 for calculations — correct
   - Users see quarterly based on annualized income

5. **Rounding**:
   - All currency shown as whole dollars (JavaScript `toLocaleString()`)
   - Math uses full precision internally

---

## 2024 Tax Law Compliance

- **Federal brackets**: IRS 2024 standard ($11,600 single 10% threshold)
- **Self-employment tax**: 15.3% on 92.35% of net (standard rate)
- **State taxes**: Pulled from 2024 state income tax rates (check annually)
- **Quarterly due dates**: Standard IRS dates (Jan 15, Apr 15, Jun 15, Sep 15)

---

**Last Updated:** 2024
**Annual Review:** Needed for 2025+ brackets
