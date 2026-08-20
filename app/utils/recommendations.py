def get_recommendations(
    attendance,
    training,
    overtime,
    rating,
    prediction
):

    recommendations = []


    if attendance < 80:

        recommendations.append(
            "Improve attendance consistency through "
            "better scheduling and attendance-support initiatives."
        )

    elif attendance < 90:

        recommendations.append(
            "Attendance is acceptable but could be improved."
        )


    if training < 10:

        recommendations.append(
            "Recommend additional professional training "
            "and skill-development opportunities."
        )


    if overtime > 40:

        recommendations.append(
            "Overtime is high. Review workload and work-life balance."
        )

    elif overtime > 25:

        recommendations.append(
            "Monitor overtime to prevent employee burnout."
        )


    if rating < 3:

        recommendations.append(
            "Consider coaching and a structured performance plan."
        )


    if prediction >= 90:

        title = "Excellent Productivity"

        color = "success"

        recommendations.append(
            "Strong performer. Consider recognition "
            "and leadership opportunities."
        )

    elif prediction >= 75:

        title = "Good Productivity"

        color = "success"

        recommendations.append(
            "Performance is healthy. Focus on skill development."
        )

    elif prediction >= 60:

        title = "Average Productivity"

        color = "warning"

        recommendations.append(
            "Consider targeted development and productivity improvements."
        )

    else:

        title = "Low Productivity"

        color = "error"

        recommendations.append(
            "Create a targeted productivity improvement plan."
        )


    if not recommendations:

        recommendations.append(
            "Employee indicators are within expected ranges."
        )


    return {

        "title": title,

        "color": color,

        "recommendations": recommendations

    }