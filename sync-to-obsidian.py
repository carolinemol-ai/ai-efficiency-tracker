#!/usr/bin/env python3
"""
Sync ai-efficiency-tracker CSV to Obsidian task files
Automatically creates/updates task markdown files in Obsidian vault
"""

import csv
import os
from datetime import datetime
from pathlib import Path

# Paths
TRACKER_CSV = Path.home() / "ai-efficiency-tracker" / "tracker.csv"
OBSIDIAN_TASKS = Path.home() / "Documents" / "Obsidian Vault" / "10 - Tasks"
OBSIDIAN_DASHBOARD = Path.home() / "Documents" / "Obsidian Vault" / "00 - Dashboard" / "📊 Time Tracking Dashboard.md"

def sanitize_filename(text):
    """Convert task name to valid filename"""
    # Remove special characters, keep alphanumeric and spaces
    valid = "".join(c if c.isalnum() or c in " -_" else "" for c in text)
    return valid.strip()[:100]  # Limit length

def get_week_number(date_str):
    """Convert date to ISO week format (2026-W04)"""
    if not date_str or date_str == "Not Started":
        return datetime.now().strftime("%Y-W%V")
    try:
        dt = datetime.strptime(date_str, "%Y-%m-%d")
        return dt.strftime("%Y-W%V")
    except:
        return datetime.now().strftime("%Y-W%V")

def create_task_file(row):
    """Create or update an Obsidian task file from CSV row"""

    # Parse data
    task_id = row.get('Task ID', '')
    category = row.get('Category', 'Uncategorized')
    task_name = row.get('Task Name', 'Unnamed Task')
    description = row.get('Description', '')
    without_ai = row.get('Without AI (est hours)', '0')
    with_ai = row.get('With AI (actual hours)', '0')
    time_saved = row.get('Time Saved', '0')
    quality = row.get('Quality (1-10)', '')
    business_impact = row.get('Business Impact', '')
    status = row.get('Status', 'Not Started')
    ai_tools = row.get('AI Tools Used', '')
    prompts = row.get('Prompts Used', '')
    output = row.get('Output/Deliverable', '')
    notes = row.get('Notes', '')
    linkedin_ideas = row.get('LinkedIn Post Ideas', '')

    # Map status
    obsidian_status = "Done" if status == "Completed" else ("In Progress" if status == "In Progress" else "Not Started")

    # Get date completed (use today if completed)
    if status == "Completed":
        date_completed = datetime.now().strftime("%Y-%m-%d")
    else:
        date_completed = ""

    week = get_week_number(date_completed)

    # Create filename
    emoji_map = {
        "Legal Setup": "🏛️",
        "Digital Presence": "🌐",
        "Service Design": "🎯",
        "Operations": "⚙️",
        "Content Marketing": "📝",
        "Systems & Processes": "🔧",
        "Community Building": "👥",
        "Client Work": "💼"
    }
    emoji = emoji_map.get(category, "📌")
    safe_name = sanitize_filename(task_name)
    filename = f"{emoji} {safe_name}.md"
    filepath = OBSIDIAN_TASKS / filename

    # Create YAML frontmatter
    content = f"""---
task-id: {task_id}
category: {category}
status: {obsidian_status}
without-ai: {without_ai}
with-ai: {with_ai}
time-saved: {time_saved}
quality: {quality if quality else 'null'}
date-completed: {date_completed if date_completed else 'null'}
week: {week}
ai-tools: {ai_tools}
---

# {emoji} {task_name}

## 📋 Description

{description}

## 💼 Business Impact

{business_impact}

## 🤖 AI Tools Used

{ai_tools}

## 💡 Prompts Used

{prompts}

## 📦 Output/Deliverable

{output}

## 📝 Notes

{notes}

## 📱 LinkedIn Post Ideas

{linkedin_ideas}

---

## ⏱️ Time Tracking

| Metric | Value |
|--------|-------|
| **Without AI (est)** | {without_ai} hours |
| **With AI (actual)** | {with_ai} hours |
| **Time Saved** | {time_saved} hours |
| **Quality Rating** | {quality}/10 |
| **Efficiency Gain** | {f"{float(time_saved)/float(without_ai)*100:.0f}%" if without_ai and float(without_ai) > 0 else "N/A"} |

---

*Created by AI Efficiency Tracker*
*Last synced: {datetime.now().strftime("%Y-%m-%d %H:%M")}*
"""

    # Write file
    filepath.write_text(content)
    return filepath

def update_dashboard_summary():
    """Update the Time Tracking Dashboard with current totals"""

    # Calculate totals from CSV
    total_hours = 0
    total_tasks = 0
    total_quality = 0

    with open(TRACKER_CSV, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row['Status'] == 'Completed':
                try:
                    if row['Time Saved']:
                        total_hours += float(row['Time Saved'])
                    total_tasks += 1
                    if row['Quality (1-10)']:
                        total_quality += float(row['Quality (1-10)'])
                except (ValueError, KeyError):
                    pass

    avg_quality = total_quality / total_tasks if total_tasks > 0 else 0

    # Read dashboard
    dashboard = OBSIDIAN_DASHBOARD.read_text()

    # Update last updated date
    dashboard = dashboard.replace(
        "*Last updated: 2026-01-07*",
        f"*Last updated: {datetime.now().strftime('%Y-%m-%d')}*"
    )

    # Add summary at top if not exists
    summary = f"""
> **📊 Quick Stats (as of {datetime.now().strftime('%Y-%m-%d')})**
> - ✅ Tasks Completed: **{total_tasks}**
> - ⏰ Total Time Saved: **{total_hours:.1f} hours**
> - ⭐ Average Quality: **{avg_quality:.1f}/10**

"""

    if "> **📊 Quick Stats" not in dashboard:
        # Add after first heading
        lines = dashboard.split('\n')
        for i, line in enumerate(lines):
            if line.startswith('---') and i > 5:
                lines.insert(i, summary)
                break
        dashboard = '\n'.join(lines)

    OBSIDIAN_DASHBOARD.write_text(dashboard)

def main():
    """Main sync function"""
    print("🔄 Syncing AI Efficiency Tracker to Obsidian...")

    # Ensure tasks directory exists
    OBSIDIAN_TASKS.mkdir(exist_ok=True)

    # Read CSV and create task files
    synced = 0
    with open(TRACKER_CSV, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Only sync completed or in-progress tasks
            if row['Status'] in ['Completed', 'In Progress']:
                filepath = create_task_file(row)
                synced += 1
                print(f"  ✓ Synced: {filepath.name}")

    # Update dashboard
    update_dashboard_summary()

    print(f"\n✅ Sync complete! {synced} tasks synced to Obsidian")
    print(f"📂 Location: {OBSIDIAN_TASKS}")
    print(f"📊 Dashboard updated: {OBSIDIAN_DASHBOARD}")

if __name__ == "__main__":
    main()
