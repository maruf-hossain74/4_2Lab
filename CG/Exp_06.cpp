
#include <iostream>
#include <cmath>
#include <graphics.h>
#include <conio.h>
using namespace std;

int main()
{
    double x[3], y[3], X[3], Y[3];
    double tx, ty, angle, rad;
    double px, py, sx, sy;
    int choice;

    cout << "Enter three vertices of triangle\n";

    for (int i = 0; i < 3; i++)
    {
        cout << "Enter x and y: ";
        cin >> x[i] >> y[i];
    }

    cout << "\n1. Translation";
    cout << "\n2. Rotation about origin";
    cout << "\n3. Rotation about pivot";
    cout << "\n4. Scaling";
    cout << "\nEnter choice: ";
    cin >> choice;

    if (choice == 1)
    {
        cout << "Enter tx and ty: ";
        cin >> tx >> ty;

        for (int i = 0; i < 3; i++)
        {
            X[i] = x[i] + tx;
            Y[i] = y[i] + ty;
        }
    }
    else if (choice == 2 || choice == 3)
    {
        cout << "Enter angle: ";
        cin >> angle;

        rad = angle * 3.14159 / 180;

        if (choice == 3)
        {
            cout << "Enter pivot point: ";
            cin >> px >> py;
        }
        else
        {
            px = 0;
            py = 0;
        }

        for (int i = 0; i < 3; i++)
        {
            X[i] = px + (x[i] - px) * cos(rad)
                      - (y[i] - py) * sin(rad);

            Y[i] = py + (x[i] - px) * sin(rad)
                      + (y[i] - py) * cos(rad);
        }
    }
    else if (choice == 4)
    {
        cout << "Enter scaling factors: ";
        cin >> sx >> sy;

        for (int i = 0; i < 3; i++)
        {
            X[i] = x[i] * sx;
            Y[i] = y[i] * sy;
        }
    }
    else
    {
        cout << "Invalid choice!";
        return 0;
    }

    cout << "\nOriginal\tTransformed\n";

    for (int i = 0; i < 3; i++)
    {
        cout << "(" << x[i] << "," << y[i] << ")"
             << "\t(" << X[i] << "," << Y[i] << ")\n";
    }

    initwindow(900, 700, "Triangle Transformation");

    // Draw coordinate axes
    setcolor(DARKGRAY);
    line(0, 350, 900, 350);
    line(450, 0, 450, 700);

    // Draw original triangle
    setcolor(WHITE);

    for (int i = 0; i < 3; i++)
    {
        int j = (i + 1) % 3;

        line(450 + round(x[i]), 350 - round(y[i]),
             450 + round(x[j]), 350 - round(y[j]));
    }

    // Draw transformed triangle
    setcolor(YELLOW);

    for (int i = 0; i < 3; i++)
    {
        int j = (i + 1) % 3;

        line(450 + round(X[i]), 350 - round(Y[i]),
             450 + round(X[j]), 350 - round(Y[j]));
    }

    getch();
    closegraph();

    return 0;
}
