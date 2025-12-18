import matplotlib.pyplot as plt
import numpy as np
from scipy import stats


completed_work = [7, 9, 8, 5, 6, 6, 5, 7, 3, 4]
deadline_iterations = None
backlog_changes = [100, 0, 1, 0, 2, 0, 3, 0, 4, 0]
sprint_burndown = [26, 22, 18, 14, 11, 5, 1, 9, 7, 5, 4]


def create_velocity_chart(completed_work):
    plt.figure(figsize=(10, 6))
    iterations = range(1, len(completed_work) + 1)

    plt.bar(iterations, completed_work, color='skyblue', alpha=0.7)
    plt.plot(iterations, completed_work, 'ro-', linewidth=2, markersize=8)

    avg_velocity = np.mean(completed_work)
    plt.axhline(y=avg_velocity, color='red', linestyle='--',
                label=f'Средняя скорость: {avg_velocity:.1f} SP/итерация')

    plt.title('Диаграмма Скорости Команды (Velocity Chart)', fontsize=14, fontweight='bold')
    plt.xlabel('Номер итерации')
    plt.ylabel('Выполнено работы (SP)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xticks(iterations)


def create_project_burndown(completed_work, backlog_changes, deadline):
    plt.figure(figsize=(12, 7))

    remaining_work = []
    current_work = backlog_changes[0]  # начальный бэклог

    for i in range(len(completed_work)):
        remaining_work.append(current_work)
        # Вычитаем выполненную работу и добавляем новые задачи
        current_work = current_work - completed_work[i]
        if i + 1 < len(backlog_changes):
            current_work += backlog_changes[i + 1]

    remaining_work.append(current_work)  # добавляем конечное значение

    iterations = range(0, len(remaining_work))

    # Строим график оставшейся работы
    plt.plot(iterations, remaining_work, 'bo-', linewidth=3, markersize=8,
             label='Фактическое сгорание')

    # Линия планового темпа
    if deadline:
        # Если задан срок
        planned_rate = [backlog_changes[0] - (backlog_changes[0] / deadline) * i
                        for i in range(deadline + 1)]
        plt.plot(range(0, deadline + 1), planned_rate, 'r--', linewidth=2,
                 label=f'План (срок: {deadline} итераций)')
    else:
        # Линейная аппроксимация если срок не задан
        x = np.array(iterations)
        y = np.array(remaining_work)
        slope, intercept, r_value, p_value, std_err = stats.linregress(x, y)
        trend_line = intercept + slope * x

        completion_iteration = int(-intercept / slope) if slope < 0 else "не определено"

        if slope < 0:
            x_trend = np.arange(0, completion_iteration + 2)
            y_trend = intercept + slope * x_trend
            plt.plot(x_trend, y_trend, 'r--', linewidth=2,
                     label=f'Тренд (R²={r_value ** 2:.2f})')

            # можно добавить вертикальную линию прогноза
            plt.axvline(x=completion_iteration + 1, color='green', linestyle=':',
                        label=f'Прогноз завершения: итерация {completion_iteration + 1}')
        else:
            plt.plot(x, trend_line, 'r--', linewidth=2,
                     label=f'Тренд (R²={r_value ** 2:.2f})')

    plt.title('Диаграмма Сгорания Проекта (Project Burndown)', fontsize=14, fontweight='bold')
    plt.xlabel('Номер итерации')
    plt.ylabel('Оставшаяся работа (SP)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xticks(iterations)


def create_sprint_burndown(sprint_data):
    plt.figure(figsize=(10, 6))

    days = range(1, len(sprint_data) + 1)

    # Фактическое сгорание
    plt.plot(days, sprint_data, 'bo-', linewidth=3, markersize=8,
             label='Фактическое сгорание')

    # Идеальное сгорание
    ideal_rate = [sprint_data[0] - (sprint_data[0] / (len(sprint_data) - 1)) * (i - 1)
                  for i in days]
    plt.plot(days, ideal_rate, 'r--', linewidth=2, label='Идеальное сгорание')

    plt.title('Диаграмма Сгорания Спринта (Sprint Burndown)', fontsize=14, fontweight='bold')
    plt.xlabel('День спринта')
    plt.ylabel('Оставшаяся работа (SP)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xticks(days)


create_velocity_chart(completed_work)
create_project_burndown(completed_work, backlog_changes, deadline_iterations)
create_sprint_burndown(sprint_burndown)
plt.show()