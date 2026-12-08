
#include <iostream>
#include <cmath>
#include <graphics.h>
#include <conio.h>
using namespace std;

int main()
{
    double x, y, nx, ny;
    double tx, ty, angle, rad;
    double sx, sy, vx, vy;
    int choice;

    cout << "Enter point P(x,y): ";
    cin >> x >> y;

    cout << "\n1. Translation of axes";
    cout << "\n2. Rotation of axes";
    cout << "\n3. Scaling of axes";
    cout << "\nEnter choice: ";
    cin >> choice;

    if (choice == 1)
    {
        cout << "Enter translation (tx ty): ";
        cin >> tx >> ty;

        nx = x - tx;
        ny = y - ty;

        vx = nx + tx;
        vy = ny + ty;
    }
    else if (choice == 2)
    {
        cout << "Enter rotation angle: ";
        cin >> angle;

        rad = angle * 3.14159265 / 180;

        nx = x * cos(rad) + y * sin(rad);
        ny = -x * sin(rad) + y * cos(rad);

        vx = nx * cos(rad) - ny * sin(rad);
        vy = nx * sin(rad) + ny * cos(rad);
    }
    else if (choice == 3)
    {
        cout << "Enter scale factors (sx sy): ";
        cin >> sx >> sy;

        if (sx == 0 || sy == 0)
        {
            cout << "Scale factors cannot be zero!";
            return 0;
        }

        nx = x / sx;
        ny = y / sy;

        vx = nx * sx;
        vy = ny * sy;
    }
    else
    {
        cout << "Invalid choice!";
        return 0;
    }

    cout << "\nNew coordinates: (" << nx << ", " << ny << ")";
    cout << "\nInverse coordinates: (" << vx << ", " << vy << ")";

    if (abs(vx - x) < 0.0001 && abs(vy - y) < 0.0001)
        cout << "\nVerification: Successful!";
    else
        cout << "\nVerification: Failed!";

    initwindow(900, 700, "Coordinate Transformation");

    // Draw coordinate axes
    setcolor(WHITE);
    line(0, 350, 900, 350);
    line(450, 0, 450, 700);

    outtextxy(870, 355, "X");
    outtextxy(455, 10, "Y");
    outtextxy(455, 355, "O");

    // Draw original point
    setcolor(GREEN);
    circle(450 + round(x), 350 - round(y), 5);
    outtextxy(450 + round(x) + 8, 350 - round(y), "Original P");

    // Draw transformed point
    setcolor(YELLOW);
    circle(450 + round(nx), 350 - round(ny), 5);
    outtextxy(450 + round(nx) + 8, 350 - round(ny), "New P");

    // Connect both points
    setcolor(LIGHTGRAY);
    line(450 + round(x), 350 - round(y),
         450 + round(nx), 350 - round(ny));

    getch();
    closegraph();

    return 0;
}
