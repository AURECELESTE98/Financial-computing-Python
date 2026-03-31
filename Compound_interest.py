#!/usr/bin/env python
# coding: utf-8

# In[20]:


# -*- coding: utf-8 -*-
"""
Compound Interest Calculator
Calculate compound interest with Python
Author: Aure Céleste Menié
Date: 2026-03-31
"""

def compound_interest(pv, rate, years):
    """
    Calculate compound interest
    :param pv: Principal (face value)
    :param rate: Annual interest rate (decimal)
    :param years: Investment years
    :return: Future value
    """
    return pv * (1 + rate) ** years


# In[22]:


def main():
    try:
        principal = float(input("face value: "))
        rate = float(input("interest (if 4% input 0.04): "))
        years = int(input("years: "))
        future_value = compound_interest(principal, rate, years)
        print(f"final return: {future_value:.2f}")
    except ValueError:
        print("Error：Please enter a valid number！")


# In[24]:


if __name__== "__main__":
    main() 

