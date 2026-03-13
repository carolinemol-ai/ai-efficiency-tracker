# AI Efficiency Tracker

**Automatically track time savings from AI-assisted work**

---

## 📊 Current Stats

⏰ **Total Time Saved:** 39.2 hours
📝 **Tasks Completed:** 5
⭐ **Average Quality:** 9.2/10
🚀 **Efficiency Multiplier:** 4.1x

*Last updated: 2026-01-28*

---

## 🗂️ Files in This System

### Core Files
- **`tracker.csv`** - Main database of all tasks and time savings
- **`daily_log.csv`** - Daily summary view
- **`totals.txt`** - Current totals at a glance

### Scripts
- **`sync-to-obsidian.py`** - Syncs tracker data to Obsidian vault
- **`sync.sh`** - Quick sync command
- **`track.sh`** - Helper script for manual tracking

---

## 🔄 How It Works

### Automatic Tracking (with Claude Code)

When you work with Claude Code, tracking is automatic:

1. **You complete a task** together with Claude
2. **Claude asks quick questions:**
   - "How long would this normally take?"
   - "Quality rating 1-10?"
3. **Claude updates tracker.csv** automatically
4. **Claude syncs to Obsidian** (your Dashboard updates!)
5. **You see your progress** in both systems

**You don't need to do anything** - just answer Claude's questions!

### Manual Sync

If you need to manually sync to Obsidian:

```bash
~/ai-efficiency-tracker/sync.sh
```

Or:

```bash
python3 ~/ai-efficiency-tracker/sync-to-obsidian.py
```

---

## 📂 Integration with Obsidian

Your tracker automatically syncs to:

**Obsidian Vault:** `/Users/carolinemol/Documents/Obsidian Vault/`

### Where Data Appears

1. **`10 - Tasks/`** folder
   - Each completed task becomes a markdown file
   - Full task details with YAML frontmatter
   - Dataview-compatible for queries

2. **`00 - Dashboard/📊 Time Tracking Dashboard.md`**
   - Dataview queries show all your metrics
   - Weekly trends, category breakdowns
   - Quality ratings and projections

3. **`00 - Dashboard/🏠 Dashboard.md`**
   - Quick stats summary
   - This week's wins
   - Updated automatically

---

## 📋 Workflow Example

### Working with Claude Code

```
You: "Help me create a workshop deck for a client"

[You work together, Claude creates the deck]

Claude: "Great! Let me track this. Quick questions:
         - How long would this normally take you?
         - Quality rating 1-10?"

You: "Normally 6 hours, quality 9/10"

Claude: [Updates tracker.csv]
        [Syncs to Obsidian]
        "Added! You saved 4 hours. Total saved: 43.2 hours"
```

**Result:**
- ✅ tracker.csv updated
- ✅ Obsidian task file created
- ✅ Dashboard shows new totals
- ✅ Dataview queries include new task

---

## 🎯 What Gets Tracked

For each task:
- **Task Name & Description**
- **Category** (Systems, Content, Client Work, etc.)
- **Time Without AI** (estimated)
- **Time With AI** (actual)
- **Time Saved** (calculated)
- **Quality Rating** (1-10)
- **Business Impact**
- **AI Tools Used**
- **Prompts Used**
- **Output/Deliverable**
- **LinkedIn Post Ideas**

---

## 📊 View Your Data

### In Terminal

**Quick totals:**
```bash
cat ~/ai-efficiency-tracker/totals.txt
```

**Recent activity:**
```bash
tail -10 ~/ai-efficiency-tracker/daily_log.csv
```

**Full tracker:**
```bash
open ~/ai-efficiency-tracker/tracker.csv
```

### In Obsidian

**Dashboard:**
- Open: `00 - Dashboard/🏠 Dashboard.md`
- See quick stats at top

**Detailed Analytics:**
- Open: `00 - Dashboard/📊 Time Tracking Dashboard.md`
- Dataview queries show:
  - Weekly trends
  - Category breakdowns
  - Biggest time savers
  - Quality ratings
  - Projections

**Individual Tasks:**
- Browse: `10 - Tasks/` folder
- Each task has full details
- Formatted with emoji icons

---

## 🤖 Claude's Tracking Promise

**When we work together, Claude will:**

✅ Automatically detect completed tasks
✅ Ask quick questions (10 seconds)
✅ Update tracker.csv
✅ Sync to Obsidian
✅ Show you running totals
✅ Never forget to track

**You just:**
- Answer quick questions
- Watch your time savings grow!

---

## 💡 Tips for Maximum Value

### Track Everything
- Even small tasks (15 min saved adds up!)
- System setup (saves time forever)
- Content creation (highly replicable)
- Research (compare before/after)

### Be Honest with Estimates
- "Without AI" = realistic time, not worst case
- Include time for revisions/edits
- Factor in research + execution

### Use the Data
- Check totals weekly
- Identify patterns (what saves most time?)
- Create LinkedIn content from wins
- Show clients your efficiency gains

---

## 📈 Weekly Review Workflow

**Friday afternoon (10 minutes):**

1. Open Obsidian Dashboard
2. Review this week's completed tasks
3. Check total hours saved
4. Note patterns (what worked best?)
5. Plan LinkedIn post from biggest win
6. Celebrate progress!

**The tracker does the math** - you just review and use the insights!

---

## 🔧 Technical Details

### CSV Format
Standard CSV with headers, readable by:
- Excel/Numbers/Google Sheets
- Python/R for analysis
- Any CSV tool

### Obsidian Format
- Markdown files with YAML frontmatter
- Compatible with Dataview plugin
- Human-readable and editable
- Version-controllable with git

### Sync Logic
- One-way sync: CSV → Obsidian
- Creates/updates task files
- Updates dashboard summaries
- Preserves manual Obsidian edits to dashboards

---

## 🆘 Troubleshooting

**Sync not working?**
```bash
python3 ~/ai-efficiency-tracker/sync-to-obsidian.py
```
Check for error messages.

**Dataview not showing data?**
- Ensure Dataview plugin is enabled in Obsidian
- Check task files have proper YAML frontmatter
- Verify file paths in queries

**Claude forgot to track?**
- Just say: "Track this!"
- Claude will ask questions and update

**Want to edit a tracked task?**
- Edit the task file in Obsidian directly, OR
- Edit tracker.csv and re-sync

---

## 📊 Value Calculation

**At €150/hour consulting rate:**

39.2 hours saved = **€5,880 in value**

This is:
- Time you can spend on billable work
- Time saved from tedious tasks
- Efficiency you can offer clients
- Proof of AI's ROI

**Track it. Measure it. Market it.**

---

## 🎯 Next Steps

1. ✅ System is set up and running
2. ✅ Claude will track automatically
3. ✅ Check Obsidian dashboard anytime
4. ✅ Use insights for content/clients
5. ✅ Watch your efficiency compound!

---

**Questions?** Just ask Claude Code: "How does the tracker work?"

**Ready to track?** Start working and Claude will handle the rest!
