#!/usr/bin/env python3
"""Verify that all MoodleMind tools are properly registered with the agent."""

from app.agent import root_agent

print("=" * 80)
print("MoodleMind Agent Tool Verification")
print("=" * 80)
print()

print(f"Agent Name: {root_agent.name}")
print(f"Agent Model: {root_agent.model}")
print()

print("Registered Tools:")
print("-" * 80)

if root_agent.tools:
    for i, tool in enumerate(root_agent.tools, 1):
        tool_name = tool.__name__ if hasattr(tool, '__name__') else str(tool)
        tool_doc = tool.__doc__ if hasattr(tool, '__doc__') else "No documentation"
        
        # Clean up docstring
        if tool_doc:
            tool_doc = tool_doc.strip().split('\n')[0]
        
        print(f"{i}. {tool_name}")
        print(f"   Description: {tool_doc}")
        print()
else:
    print("No tools registered!")
    print()

print("=" * 80)
print(f"Total Tools Registered: {len(root_agent.tools) if root_agent.tools else 0}")
print("=" * 80)
print()

# Verify expected tools
expected_tools = [
    'get_course_materials',
    'read_pdf_content',
    'get_student_assignments',
    'get_historical_exams'
]

if root_agent.tools:
    registered_tool_names = [
        tool.__name__ if hasattr(tool, '__name__') else str(tool)
        for tool in root_agent.tools
    ]
    
    print("Verification Results:")
    print("-" * 80)
    
    all_present = True
    for expected in expected_tools:
        if expected in registered_tool_names:
            print(f"✓ {expected} - REGISTERED")
        else:
            print(f"✗ {expected} - MISSING")
            all_present = False
    
    print()
    if all_present:
        print("✓ All expected tools are properly registered!")
    else:
        print("✗ Some tools are missing!")
else:
    print("✗ No tools registered - agent configuration may be incorrect!")

print("=" * 80)
