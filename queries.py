"""
Snowflake Query Functions - Mock Data Layer
Returns realistic sample data for all 12 dashboards
Ready for real Snowflake connection integration
"""

import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import random

# ============================================================================
# HELPER FUNCTIONS FOR MOCK DATA GENERATION
# ============================================================================

def generate_date_range(start_date, end_date):
    """Generate list of dates between start and end"""
    return [(start_date + timedelta(days=i)).strftime('%Y-%m-%d') 
            for i in range((end_date - start_date).days + 1)]

def random_walk(start, steps, volatility=0.1, trend=0):
    """Generate random walk data"""
    values = [start]
    for _ in range(steps - 1):
        change = random.gauss(trend, volatility)
        values.append(max(values[-1] * (1 + change), 0))
    return values

# ============================================================================
# DASHBOARD 1: Executive Summary
# ============================================================================

@st.cache_data(ttl=300)
def load_account_summary(start_date, end_date):
    """Load executive summary metrics"""
    days = (end_date - start_date).days
    
    # Generate daily credit usage
    daily_credits = random_walk(1000, days, volatility=0.15, trend=0.001)
    daily_usage = [
        {
            'date': date,
            'credits': round(credits, 0)
        }
        for date, credits in zip(generate_date_range(start_date, end_date), daily_credits)
    ]
    
    total_credits = sum(d['credits'] for d in daily_usage)
    
    return {
        'total_credits': total_credits,
        'monthly_cost': total_credits * 3.0,  # $3/credit
        'budget_pct': 78.5,
        'budget_delta': 2.3,
        'credit_delta': 5.2,
        'cost_delta': 156.0,
        'warehouse_count': 4,
        'warehouse_delta': 0,
        'daily_usage': daily_usage,
        'warehouse_distribution': [
            {'warehouse': 'COMPUTE_WH', 'credits': total_credits * 0.40},
            {'warehouse': 'ANALYTICS_WH', 'credits': total_credits * 0.35},
            {'warehouse': 'DS_SANDBOX', 'credits': total_credits * 0.20},
            {'warehouse': 'REPORTING_WH', 'credits': total_credits * 0.05},
        ],
        'alerts': [
            {'severity': 'warning', 'title': 'High Query Duration', 'message': 'DS_SANDBOX warehouse: avg 12.3s (p95: 45s)'},
            {'severity': 'info', 'title': 'Auto-suspend disabled', 'message': 'REPORTING_WH does not have auto-suspend enabled'},
        ]
    }

# ============================================================================
# DASHBOARD 2: Financial Overview
# ============================================================================

@st.cache_data(ttl=300)
def load_financial_data(start_date, end_date):
    """Load financial analysis data"""
    days = (end_date - start_date).days
    total_credits = 28200
    
    return {
        'compute_cost': total_credits * 2.5,
        'cloud_cost': total_credits * 0.5,
        'mrr': 84600,  # Monthly run rate
        'forecast_30d': 89500,
        'cost_by_warehouse': [
            {'warehouse': 'COMPUTE_WH', 'cost': 33600},
            {'warehouse': 'ANALYTICS_WH', 'cost': 29400},
            {'warehouse': 'DS_SANDBOX', 'cost': 16800},
            {'warehouse': 'REPORTING_WH', 'cost': 4200},
        ],
        'monthly_trend': [
            {'month': '2026-02', 'cost': 72000},
            {'month': '2026-03', 'cost': 78500},
            {'month': '2026-04', 'cost': 82300},
            {'month': '2026-05', 'cost': 84600},
        ],
        'budget_status': {
            'limit': 100000,
            'used': 84600,
            'remaining': 15400,
            'used_pct': 84.6,
        }
    }

# ============================================================================
# DASHBOARD 10: User Behavior & Cost Attribution (NEW)
# ============================================================================

@st.cache_data(ttl=300)
def load_user_behaviors(start_date, end_date):
    """Load user behavior and cost attribution data"""
    users = [
        {'user': 'data_eng_1', 'tier': 'Top 1%', 'credits': 8200, 'queries': 1250, 'failure_rate': 2.1, 'avg_duration': 45},
        {'user': 'data_eng_2', 'tier': 'Top 1%', 'credits': 7850, 'queries': 980, 'failure_rate': 3.5, 'avg_duration': 52},
        {'user': 'ml_scientist_1', 'tier': 'Top 1%', 'credits': 6300, 'queries': 450, 'failure_rate': 12.3, 'avg_duration': 180},
        {'user': 'analyst_1', 'tier': 'Top 10%', 'credits': 3200, 'queries': 850, 'failure_rate': 1.2, 'avg_duration': 15},
        {'user': 'analyst_2', 'tier': 'Top 10%', 'credits': 2950, 'queries': 720, 'failure_rate': 0.8, 'avg_duration': 12},
    ]
    
    total_credits = 28200
    top_1pct_credits = sum(u['credits'] for u in users[:3])
    
    return {
        'top_1pct_count': 3,
        'top_1pct_pct': (top_1pct_credits / total_credits) * 100,
        'avg_failure_rate': 4.0,
        'issue_count': 1,
        'tier_breakdown': [
            {'tier': 'Top 1%', 'count': 3, 'pct': 32.5},
            {'tier': 'Top 10%', 'count': 8, 'pct': 35.2},
            {'tier': 'Top 25%', 'count': 15, 'pct': 22.1},
            {'tier': 'Normal', 'count': 74, 'pct': 10.2},
        ],
        'top_consumers': users,
        'query_complexity': [
            {'bucket': '0-5s', 'count': 2450},
            {'bucket': '5-10s', 'count': 850},
            {'bucket': '10-30s', 'count': 320},
            {'bucket': '30-60s', 'count': 85},
            {'bucket': '>60s', 'count': 35},
        ],
        'user_detail': [
            {'user': u['user'], 'credits': u['credits'], 'queries': u['queries'], 
             'failure_rate': u['failure_rate'], 'avg_duration': u['avg_duration'], 'tier': u['tier']}
            for u in users
        ]
    }

# ============================================================================
# DASHBOARD 11: Cortex Model Optimization (NEW)
# ============================================================================

@st.cache_data(ttl=300)
def load_model_effectiveness(start_date, end_date):
    """Load model optimization data"""
    models = [
        {'model': 'Arctic', 'credits': 1850, 'usage_count': 23600, 'cost_per_call': 0.078, 'tier': 'Recommended'},
        {'model': 'Mistral Large', 'credits': 1420, 'usage_count': 8900, 'cost_per_call': 0.160, 'tier': 'Expensive'},
        {'model': 'Mistral 7B', 'credits': 680, 'usage_count': 11200, 'cost_per_call': 0.061, 'tier': 'Budget'},
    ]
    
    total_cortex = 3679
    
    return {
        'total_credits': total_cortex,
        'model_count': 3,
        'potential_savings': 850,  # Switching away from Mistral Large
        'misaligned_pct': 18.5,
        'model_breakdown': models,
        'appropriateness_issues': [
            {
                'severity': 'critical',
                'issue': 'COMPLETE used for classification',
                'current': '150 calls at COMPLETE (0.16 cr/call)',
                'recommended': 'Switch to CLASSIFY_TEXT (0.002 cr/call)',
                'savings': 24000,
            },
            {
                'severity': 'warning',
                'issue': 'Mistral Large overused',
                'current': '8,900 calls at Mistral Large (0.160 cr/call)',
                'recommended': 'Use Arctic for 60% cost reduction',
                'savings': 12000,
            },
        ],
        'effectiveness': [
            {'model': 'Arctic', 'usage': 23600, 'credits': 1850, 'cost_per_call': 0.078, 'quality': 'High', 'recommendation': '✅ Optimal'},
            {'model': 'Mistral Large', 'usage': 8900, 'credits': 1420, 'cost_per_call': 0.160, 'quality': 'High', 'recommendation': '⚠️ Overused'},
            {'model': 'Mistral 7B', 'usage': 11200, 'credits': 680, 'cost_per_call': 0.061, 'quality': 'Medium', 'recommendation': '✅ Good'},
        ]
    }

# ============================================================================
# DASHBOARD 12: ML Workload Intelligence (NEW)
# ============================================================================

@st.cache_data(ttl=300)
def load_ml_workload_summary(start_date, end_date):
    """Load ML workload intelligence data"""
    return {
        'workflow_count': 12,
        'power_users': 3,
        'caching_savings': 45000,  # Monthly potential
        'total_credits': 3679,
        'pattern_breakdown': [
            {'pattern': 'Agent/UDF', 'credits': 1850},
            {'pattern': 'Stored Procedure', 'credits': 1200},
            {'pattern': 'CTE/Complex', 'credits': 450},
            {'pattern': 'Simple Calls', 'credits': 179},
        ],
        'engagement_distribution': [
            {'level': 'Power (>100 calls)', 'count': 3},
            {'level': 'Active (20-100)', 'count': 8},
            {'level': 'Occasional (<20)', 'count': 89},
        ],
        'expensive_workflows': [
            {
                'name': 'model_classifier',
                'pattern': 'Agent/UDF',
                'daily_cost': 75.0,  # $75/day without caching
            },
            {
                'name': 'embeddings_batch',
                'pattern': 'Stored Procedure',
                'daily_cost': 42.0,
            },
        ],
        'workload_detail': [
            {'workflow': 'model_classifier', 'type': 'Agent', 'calls': 500, 'daily_cost': 75, 'opportunity': 'Cache results'},
            {'workflow': 'embeddings_batch', 'type': 'Stored Proc', 'calls': 280, 'daily_cost': 42, 'opportunity': 'Batch inputs'},
            {'workflow': 'sentiment_analysis', 'type': 'Agent', 'calls': 150, 'daily_cost': 22, 'opportunity': 'Cache'},
        ]
    }

# ============================================================================
# PLACEHOLDER FUNCTIONS FOR REMAINING DASHBOARDS
# ============================================================================

@st.cache_data(ttl=300)
def load_warehouse_details(start_date, end_date):
    return {'warehouses': []}

@st.cache_data(ttl=300)
def load_cortex_intelligence(start_date, end_date):
    return {'services': []}

@st.cache_data(ttl=300)
def load_resource_management(start_date, end_date):
    return {'resources': []}

@st.cache_data(ttl=300)
def load_query_analysis(start_date, end_date):
    return {'queries': []}

@st.cache_data(ttl=300)
def load_user_attribution(start_date, end_date):
    return {'users': []}

@st.cache_data(ttl=300)
def load_anomalies(start_date, end_date):
    return {'anomalies': []}

@st.cache_data(ttl=300)
def load_optimization_roadmap(start_date, end_date):
    return {'opportunities': []}

@st.cache_data(ttl=300)
def load_cortex_detailed(start_date, end_date):
    return {'cortex': []}

@st.cache_data(ttl=300)
def load_cortex_user_adoption(start_date, end_date):
    return {'adoption': []}

@st.cache_data(ttl=300)
def load_cortex_agents(start_date, end_date):
    return {'agents': []}