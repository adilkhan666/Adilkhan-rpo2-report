import numpy as np
import matplotlib.pyplot as plt
import matplotlib
matplotlib.rcParams['font.family'] = 'DejaVu Sans'

np.random.seed(42)
regions = ['Алматы', 'Астана', 'Шымкент', 'Атырау', 'Қарағанды']

region_data = {
    'Алматы':    np.random.normal(350000, 80000, 50),
    'Астана':    np.random.normal(420000, 90000, 40),
    'Шымкент':   np.random.normal(200000, 50000, 35),
    'Атырау':    np.random.normal(180000, 45000, 30),
    'Қарағанды': np.random.normal(160000, 40000, 25),
}

print("=" * 55)
print(f"{'Өңір':<15} {'Орта':<12} {'Ст.ауытқу':<12} {'Аномалия'}")
print("=" * 55)

for region, amounts in region_data.items():
    mean = np.mean(amounts)
    std = np.std(amounts)
    threshold = mean + 2 * std
    anomalies = amounts[amounts > threshold]
    print(f"{region:<15} {mean:<12.0f} {std:<12.0f} {len(anomalies)} өтінім")

print("=" * 55)

hours = list(range(8, 22))
app_counts = [12, 25, 45, 67, 89, 102, 95, 88, 76, 65, 54, 43, 35, 28]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

ax1.bar(hours, app_counts, color='steelblue', edgecolor='white', linewidth=0.5)
ax1.set_xlabel('Сағат')
ax1.set_ylabel('Өтінімдер саны')
ax1.set_title('Сағаттар бойынша өтінімдер саны')
ax1.set_xticks(hours)
ax1.grid(axis='y', alpha=0.3)


days = list(range(1, 31))
rejection_rates = np.random.normal(22, 5, 30).clip(5, 45)

ax2.plot(days, rejection_rates, color='crimson', linewidth=2, marker='o', markersize=3)
ax2.axhline(y=np.mean(rejection_rates), color='orange', linestyle='--', label=f'Орта: {np.mean(rejection_rates):.1f}%')
ax2.fill_between(days, rejection_rates, alpha=0.1, color='crimson')
ax2.set_xlabel('Күн')
ax2.set_ylabel('Бас тарту пайызы (%)')
ax2.set_title('Автоскоринг бас тарту динамикасы')
ax2.legend()
ax2.grid(alpha=0.3)

plt.tight_layout()
plt.savefig('analytics_charts.png', dpi=150, bbox_inches='tight')
plt.show()
print("График сақталды: analytics_charts.png")