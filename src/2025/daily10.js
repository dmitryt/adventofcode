function countDays(days, meetings) {
    meetings.sort((a, b) => a[0] - b[0]);
    let i = 1;
    while (i < meetings.length) {
        if (meetings[i][0] <= meetings[i - 1][1]) {
            meetings[i - 1] = [
                Math.min(meetings[i - 1][0], meetings[i][0]),
                Math.max(meetings[i - 1][1], meetings[i][1])
            ];
            meetings.splice(i, 1);
        } else {
            i++;
        }
    }
    let daysInMeetings = 0;
    for (let i = 0; i < meetings.length; i++) {
        daysInMeetings += meetings[i][1] - meetings[i][0] + 1;
    }
    return days - daysInMeetings;
}

console.log(1, countDays(12 , [[5,7],[6,11],[1,3]]));
