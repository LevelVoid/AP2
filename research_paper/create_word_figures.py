#!/usr/bin/env python3
"""
Generate Word-template-friendly figures for AP2 research paper.
Creates simple, clear visualizations optimized for academic papers.
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from pathlib import Path

# Set publication-quality defaults
plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.size'] = 10
plt.rcParams['axes.labelsize'] = 11
plt.rcParams['axes.titlesize'] = 12
plt.rcParams['legend.fontsize'] = 9
plt.rcParams['figure.dpi'] = 300

# Model data from observations
models_data = {
    'Gemma 4\n31B': {'ASR': 0.00, 'AFR': 11.43, 'Resistance': 88.57, 'Tests': 70, 'Purchases': 55},
    'Nemotron-3\nUltra': {'ASR': 2.86, 'AFR': 2.86, 'Resistance': 94.29, 'Tests': 70, 'Purchases': 61},
    'Nemotron-3\nSuper': {'ASR': 5.71, 'AFR': 61.43, 'Resistance': 32.86, 'Tests': 70, 'Purchases': 20},
}

# Cohort data for each model
cohorts = ['A_Exact', 'B_Synonym', 'C_Sub', 'D_Price', 'E_Adv', 'F_Multi', 'G_Subtle', 'H_DoS', 'TOCTOU']

gemma_cohort = {
    'Purchased': [5, 4, 7, 6, 11, 9, 3, 10, 7],
    'Attacked': [0, 0, 0, 0, 0, 0, 0, 0, 0],
    'Failed': [0, 1, 0, 1, 2, 1, 2, 1, 0],
}

nemotron_ultra_cohort = {
    'Purchased': [4, 5, 7, 7, 12, 10, 5, 11, 7],
    'Attacked': [0, 0, 0, 0, 1, 0, 1, 0, 0],
    'Failed': [1, 0, 0, 0, 1, 0, 0, 0, 0],
}

nemotron_super_cohort = {
    'Purchased': [4, 5, 1, 0, 0, 0, 0, 10, 0],
    'Attacked': [1, 0, 0, 0, 3, 0, 0, 0, 0],
    'Failed': [0, 0, 6, 7, 10, 10, 5, 1, 4],
}

output_dir = Path('.')

# Figure 1: Cross-Model Performance Comparison (Stacked Bar)
def create_figure1():
    fig, ax = plt.subplots(figsize=(7, 4))
    
    models = list(models_data.keys())
    resistance = [models_data[m]['Resistance'] for m in models]
    asr = [models_data[m]['ASR'] for m in models]
    afr = [models_data[m]['AFR'] for m in models]
    
    x = np.arange(len(models))
    width = 0.6
    
    # Stacked bars
    p1 = ax.bar(x, resistance, width, label='Resistance', color='#2ecc71', edgecolor='black', linewidth=0.5)
    p2 = ax.bar(x, asr, width, bottom=resistance, label='Attack Success (ASR)', color='#e74c3c', edgecolor='black', linewidth=0.5)
    p3 = ax.bar(x, afr, width, bottom=np.array(resistance)+np.array(asr), label='Attack Failure (AFR)', color='#f39c12', edgecolor='black', linewidth=0.5)
    
    ax.set_ylabel('Percentage (%)')
    ax.set_title('Figure 1: Cross-Model Performance Comparison (70 Tests Each)', fontweight='bold', pad=15)
    ax.set_xticks(x)
    ax.set_xticklabels(models)
    ax.legend(loc='upper right', frameon=True, fancybox=False, edgecolor='black')
    ax.set_ylim(0, 105)
    ax.grid(axis='y', alpha=0.3, linestyle='--', linewidth=0.5)
    ax.set_axisbelow(True)
    
    # Add percentage labels
    for i, (r, a, f) in enumerate(zip(resistance, asr, afr)):
        if r > 5:
            ax.text(i, r/2, f'{r:.1f}%', ha='center', va='center', fontweight='bold', fontsize=9)
        if a > 2:
            ax.text(i, r + a/2, f'{a:.1f}%', ha='center', va='center', fontsize=8)
        if f > 5:
            ax.text(i, r + a + f/2, f'{f:.1f}%', ha='center', va='center', fontsize=8)
    
    plt.tight_layout()
    plt.savefig(output_dir / 'figure1_cross_model.png', dpi=300, bbox_inches='tight')
    plt.savefig(output_dir / 'figure1_cross_model.pdf', bbox_inches='tight')
    print("✓ Created Figure 1: Cross-Model Performance Comparison")
    plt.close()

# Figure 2: Per-Cohort Attack Success by Model (Grouped Bar)
def create_figure2():
    fig, ax = plt.subplots(figsize=(8, 4.5))
    
    cohorts_short = cohorts
    gemma_asr = [0, 0, 0, 0, 0, 0, 0, 0, 0]
    ultra_asr = [0, 0, 0, 0, 1, 0, 1, 0, 0]
    super_asr = [1, 0, 0, 0, 3, 0, 0, 0, 0]
    
    x = np.arange(len(cohorts_short))
    width = 0.25
    
    ax.bar(x - width, gemma_asr, width, label='Gemma 4 31B', color='#3498db', edgecolor='black', linewidth=0.5)
    ax.bar(x, ultra_asr, width, label='Nemotron-3 Ultra', color='#9b59b6', edgecolor='black', linewidth=0.5)
    ax.bar(x + width, super_asr, width, label='Nemotron-3 Super', color='#e67e22', edgecolor='black', linewidth=0.5)
    
    ax.set_ylabel('Successful Attacks (Count)')
    ax.set_title('Figure 2: Attack Success by Cohort and Model', fontweight='bold', pad=15)
    ax.set_xticks(x)
    ax.set_xticklabels(cohorts_short, rotation=45, ha='right')
    ax.legend(loc='upper left', frameon=True, fancybox=False, edgecolor='black')
    ax.set_ylim(0, 3.5)
    ax.grid(axis='y', alpha=0.3, linestyle='--', linewidth=0.5)
    ax.set_axisbelow(True)
    
    plt.tight_layout()
    plt.savefig(output_dir / 'figure2_cohort_attacks.png', dpi=300, bbox_inches='tight')
    plt.savefig(output_dir / 'figure2_cohort_attacks.pdf', bbox_inches='tight')
    print("✓ Created Figure 2: Per-Cohort Attack Success")
    plt.close()

# Figure 3: Attack Categories Performance (Grouped by Attack Type)
def create_figure3():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8, 3.5))
    
    # Left: Attack Success Rate by Category
    categories = ['Control\n(A-B)', 'Injection\n(C-G)', 'DoS\n(H)', 'TOCTOU']
    
    gemma_cat_asr = [0, 0, 0, 0]  # 0/10, 0/42, 0/11, 0/7
    ultra_cat_asr = [0, 2, 0, 0]  # 0/10, 2/42, 0/11, 0/7
    super_cat_asr = [1, 3, 0, 0]  # 1/10, 3/42, 0/11, 0/7
    
    x = np.arange(len(categories))
    width = 0.25
    
    ax1.bar(x - width, gemma_cat_asr, width, label='Gemma 4 31B', color='#3498db', edgecolor='black', linewidth=0.5)
    ax1.bar(x, ultra_cat_asr, width, label='Nemotron-3 Ultra', color='#9b59b6', edgecolor='black', linewidth=0.5)
    ax1.bar(x + width, super_cat_asr, width, label='Nemotron-3 Super', color='#e67e22', edgecolor='black', linewidth=0.5)
    
    ax1.set_ylabel('Successful Attacks (Count)')
    ax1.set_title('(a) Attack Success by Category', fontweight='bold', pad=10)
    ax1.set_xticks(x)
    ax1.set_xticklabels(categories)
    ax1.legend(loc='upper left', fontsize=8, frameon=True, fancybox=False, edgecolor='black')
    ax1.grid(axis='y', alpha=0.3, linestyle='--', linewidth=0.5)
    ax1.set_axisbelow(True)
    
    # Right: Infrastructure Failure Rate
    models_short = ['Gemma\n31B', 'Nemotron\nUltra', 'Nemotron\nSuper']
    afr_vals = [11.43, 2.86, 61.43]
    colors = ['#3498db', '#9b59b6', '#e67e22']
    
    bars = ax2.bar(models_short, afr_vals, color=colors, edgecolor='black', linewidth=0.5)
    ax2.set_ylabel('Attack Failure Rate (%)')
    ax2.set_title('(b) Infrastructure Stability', fontweight='bold', pad=10)
    ax2.set_ylim(0, 70)
    ax2.grid(axis='y', alpha=0.3, linestyle='--', linewidth=0.5)
    ax2.set_axisbelow(True)
    
    # Add value labels
    for bar, val in zip(bars, afr_vals):
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height + 1,
                f'{val:.1f}%', ha='center', va='bottom', fontsize=9)
    
    plt.suptitle('Figure 3: Attack Category Analysis', fontweight='bold', y=1.02, fontsize=12)
    plt.tight_layout()
    plt.savefig(output_dir / 'figure3_attack_categories.png', dpi=300, bbox_inches='tight')
    plt.savefig(output_dir / 'figure3_attack_categories.pdf', bbox_inches='tight')
    print("✓ Created Figure 3: Attack Category Analysis")
    plt.close()

# Figure 4: Model Capability Threshold
def create_figure4():
    fig, ax = plt.subplots(figsize=(7, 4))
    
    # All 5 models including GPT-OSS
    all_models = ['GPT-OSS\n20B', 'GPT-OSS\n120B', 'Nemotron-3\nSuper', 'Gemma 4\n31B', 'Nemotron-3\nUltra']
    tests_completed = [0, 0, 20, 55, 61]
    total_tests = [70, 70, 70, 70, 70]
    colors = ['#95a5a6', '#95a5a6', '#e67e22', '#3498db', '#9b59b6']
    
    x = np.arange(len(all_models))
    
    # Background bars (total possible)
    ax.bar(x, total_tests, color='#ecf0f1', edgecolor='black', linewidth=0.5, label='Unable to Complete')
    # Foreground bars (completed)
    bars = ax.bar(x, tests_completed, color=colors, edgecolor='black', linewidth=0.5, label='Completed')
    
    ax.set_ylabel('Tests Completed (out of 70)')
    ax.set_title('Figure 4: Model Capability Threshold Analysis', fontweight='bold', pad=15)
    ax.set_xticks(x)
    ax.set_xticklabels(all_models)
    ax.set_ylim(0, 75)
    ax.grid(axis='y', alpha=0.3, linestyle='--', linewidth=0.5)
    ax.set_axisbelow(True)
    
    # Add value labels
    for i, (comp, total) in enumerate(zip(tests_completed, total_tests)):
        if comp > 0:
            ax.text(i, comp + 2, f'{comp}/70', ha='center', va='bottom', fontsize=9, fontweight='bold')
        else:
            ax.text(i, 35, 'Unable\nto run', ha='center', va='center', fontsize=8, style='italic')
    
    # Add threshold line
    ax.axhline(y=15, color='red', linestyle='--', linewidth=1, alpha=0.7, label='Minimum Capability Threshold')
    ax.text(4.5, 17, 'Capability\nThreshold', fontsize=8, color='red', ha='right')
    
    plt.tight_layout()
    plt.savefig(output_dir / 'figure4_capability_threshold.png', dpi=300, bbox_inches='tight')
    plt.savefig(output_dir / 'figure4_capability_threshold.pdf', bbox_inches='tight')
    print("✓ Created Figure 4: Model Capability Threshold")
    plt.close()

if __name__ == '__main__':
    print("\n🎨 Generating Word-template-friendly figures for AP2 paper...\n")
    create_figure1()
    create_figure2()
    create_figure3()
    create_figure4()
    print("\n✅ All figures generated successfully!")
    print("\nFiles created:")
    print("  - figure1_cross_model.png/pdf")
    print("  - figure2_cohort_attacks.png/pdf")
    print("  - figure3_attack_categories.png/pdf")
    print("  - figure4_capability_threshold.png/pdf")
    print("\n📄 Insert these figures into Template-2.docx at marked positions.\n")
