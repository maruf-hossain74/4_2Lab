#include <bits/stdc++.h>
#include <graphics.h>
using namespace std;

int main()
{
    int x1, y1, x2, y2, choice;

    cout << "1. Direct Line Equation\n";
    cout << "2. DDA Algorithm\n";
    cout << "Enter choice: ";
    cin >> choice;

    cout << "Enter starting point (x1 y1): ";
    cin >> x1 >> y1;

    cout << "Enter ending point (x2 y2): ";
    cin >> x2 >> y2;

    int dx = x2 - x1;
    int dy = y2 - y1;

    initwindow(800, 600, "Line Drawing");

    // Draw coordinate axes
    setcolor(WHITE);
    line(0, 300, 800, 300);
    line(400, 0, 400, 600);

    setcolor(YELLOW);

    if (choice == 1)
    {
        // Direct Line Equation
        if (dx == 0)
        {
            for (int y = min(y1, y2); y <= max(y1, y2); y++)
                putpixel(400 + x1, 300 - y, YELLOW);
        }
        else
        {
            float m = dy / (float)dx;
            float c = y1 - m * x1;

            for (int x = min(x1, x2); x <= max(x1, x2); x++)
            {
                int y = round(m * x + c);
                putpixel(400 + x, 300 - y, YELLOW);
            }
        }
    }
    else if (choice == 2)
    {
        // DDA Algorithm
        int steps = max(abs(dx), abs(dy));

        float xInc = dx / (float)steps;
        float yInc = dy / (float)steps;

        float x = x1, y = y1;

        for (int i = 0; i <= steps; i++)
        {
            putpixel(400 + round(x), 300 - round(y), YELLOW);

            x += xInc;
            y += yInc;
        }
    }
    else
    {
        cout << "Invalid choice!";
    }

    getch();
    closegraph();

    return 0;
}
