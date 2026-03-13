#!/bin/bash
# AI Efficiency Tracker
# Automatically track time savings when using AI

TRACKER_FILE="$HOME/ai-efficiency-tracker/tracker.csv"
CURRENT_TASK_FILE="$HOME/ai-efficiency-tracker/current_task.txt"

# Function to start tracking a task
start_task() {
    if [ -z "$1" ]; then
        echo "❌ Please provide a task description"
        echo "Usage: track-start 'Task description'"
        return 1
    fi

    echo "$(date '+%Y-%m-%d %H:%M:%S')|$1" > "$CURRENT_TASK_FILE"
    echo "⏱️  Started tracking: $1"
    echo "📝 When done, run: track-complete <hours_saved> <quality_1-10>"
}

# Function to complete a task
complete_task() {
    if [ ! -f "$CURRENT_TASK_FILE" ]; then
        echo "❌ No task currently being tracked"
        echo "Start a task first with: track-start 'Task description'"
        return 1
    fi

    local hours_saved=${1:-1}
    local quality=${2:-8}
    local impact=${3:-"Task completed"}

    # Read current task
    local task_data=$(cat "$CURRENT_TASK_FILE")
    local start_time=$(echo "$task_data" | cut -d'|' -f1)
    local task_name=$(echo "$task_data" | cut -d'|' -f2)

    # Calculate actual time spent
    local start_epoch=$(date -j -f "%Y-%m-%d %H:%M:%S" "$start_time" "+%s")
    local end_epoch=$(date "+%s")
    local duration_seconds=$((end_epoch - start_epoch))
    local actual_hours=$(echo "scale=2; $duration_seconds / 3600" | bc)

    echo ""
    echo "✅ Task Completed: $task_name"
    echo "⏱️  Time spent: $actual_hours hours"
    echo "💰 Time saved: $hours_saved hours"
    echo "⭐ Quality: $quality/10"
    echo "🎯 Impact: $impact"
    echo ""

    # Log to CSV
    echo "$(date '+%Y-%m-%d'),\"$task_name\",$actual_hours,$hours_saved,$quality,\"$impact\"" >> "$HOME/ai-efficiency-tracker/daily_log.csv"

    # Update totals
    update_totals

    # Clear current task
    rm "$CURRENT_TASK_FILE"
}

# Function to show current stats
show_stats() {
    echo ""
    echo "📊 YOUR AI EFFICIENCY STATS"
    echo "═══════════════════════════════════════"

    if [ -f "$HOME/ai-efficiency-tracker/totals.txt" ]; then
        cat "$HOME/ai-efficiency-tracker/totals.txt"
    else
        echo "No tasks tracked yet. Start with: track-start 'Task name'"
    fi

    echo ""

    if [ -f "$CURRENT_TASK_FILE" ]; then
        local task_data=$(cat "$CURRENT_TASK_FILE")
        local task_name=$(echo "$task_data" | cut -d'|' -f2)
        echo "🔄 Currently tracking: $task_name"
    fi

    echo ""
}

# Function to update running totals
update_totals() {
    if [ ! -f "$HOME/ai-efficiency-tracker/daily_log.csv" ]; then
        return
    fi

    local total_saved=$(awk -F',' '{sum+=$4} END {printf "%.1f", sum}' "$HOME/ai-efficiency-tracker/daily_log.csv")
    local total_tasks=$(wc -l < "$HOME/ai-efficiency-tracker/daily_log.csv" | tr -d ' ')
    local avg_quality=$(awk -F',' '{sum+=$5; count++} END {printf "%.1f", sum/count}' "$HOME/ai-efficiency-tracker/daily_log.csv")

    cat > "$HOME/ai-efficiency-tracker/totals.txt" <<EOF
⏰ Total Time Saved: $total_saved hours
📝 Tasks Completed: $total_tasks
⭐ Average Quality: $avg_quality/10
🚀 Efficiency Multiplier: $(echo "scale=1; $total_saved / ($total_tasks * 0.5)" | bc)x
EOF
}

# Function to add manual task (for past tasks)
log_past_task() {
    if [ -z "$1" ] || [ -z "$2" ] || [ -z "$3" ]; then
        echo "❌ Missing parameters"
        echo "Usage: track-log 'Task name' <hours_saved> <quality_1-10> '<impact>'"
        return 1
    fi

    local impact=${4:-"Task completed"}

    echo "$(date '+%Y-%m-%d'),\"$1\",$2,$2,$3,\"$impact\"" >> "$HOME/ai-efficiency-tracker/daily_log.csv"
    echo "✅ Logged: $1 (saved $2 hours, quality $3/10)"
    echo "🎯 Impact: $impact"
    update_totals
}

# Initialize daily log if it doesn't exist
if [ ! -f "$HOME/ai-efficiency-tracker/daily_log.csv" ]; then
    echo "Date,Task,Actual Hours,Hours Saved,Quality,Business Impact" > "$HOME/ai-efficiency-tracker/daily_log.csv"
fi

# Parse command
case "$1" in
    "start")
        start_task "$2"
        ;;
    "complete")
        complete_task "$2" "$3"
        ;;
    "stats")
        show_stats
        ;;
    "log")
        log_past_task "$2" "$3" "$4"
        ;;
    *)
        echo "🤖 AI Efficiency Tracker"
        echo ""
        echo "Commands:"
        echo "  track-start 'Task description'                    - Start tracking a task"
        echo "  track-complete <hours_saved> <quality> '<impact>' - Mark current task as done"
        echo "  track-log 'Task' <hours_saved> <quality> '<impact>' - Log a past task"
        echo "  track-stats                                       - View your stats"
        echo ""
        echo "Example:"
        echo "  track-start 'Write LinkedIn post'"
        echo "  [do the work with Claude]"
        echo "  track-complete 1 10 '12k views - 12x typical reach'"
        ;;
esac
