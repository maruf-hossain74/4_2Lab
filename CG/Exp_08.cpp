
#include <bits/stdc++.h>
#include <graphics.h>
#include <conio.h>
using namespace std;

int main()
{
    double x[4], y[4];
    double X[4], Y[4];
    double hx, hy;
    int choice;

    cout << "Enter four rectangle corners:\n";

    for (int i = 0; i < 4; i++)
    {
        cout << "Enter x and y: ";
        cin >> x[i] >> y[i];
    }

    cout << "\n1. X-Shearing";
    cout << "\n2. Y-Shearing";
    cout << "\n3. Combined XY-Shearing";
    cout << "\nEnter choice: ";
    cin >> choice;

    if (choice == 1)
    {
        cout << "Enter X shear factor: ";
        cin >> hx;

        hy = 0;

        cout << "\nTransformation Matrix:\n";
        cout << "[ 1  " << hx << " ]\n";
        cout << "[ 0   1 ]\n";

    }
    else if (choice == 2)
    {
        cout << "Enter Y shear factor: ";
        cin >> hy;

        hx = 0;

        cout << "\nTransformation Matrix:\n";
        cout << "[ 1   0 ]\n";
        cout << "[ " << hy << "  1 ]\n";
    }
    else if (choice == 3)
    {
        cout << "Enter X and Y shear factors: ";
        cin >> hx >> hy;

        cout << "\nTransformation Matrix:\n";
        cout << "[ 1  " << hx << " ]\n";
        cout << "[ " << hy << "  1 ]\n";
    }
    else
    {
        cout << "Invalid choice!";
        return 0;
    }

    // Calculate new rectangle corners
    for (int i = 0; i < 4; i++)
    {
        X[i] = x[i] + hx * y[i];
        Y[i] = y[i] + hy * x[i];
    }

    // Display coordinates
    cout << "\nOriginal\tSheared\n";

    for (int i = 0; i < 4; i++)
    {
        cout << "(" << x[i] << "," << y[i] << ")"
             << "\t(" << X[i] << "," << Y[i] << ")\n";
    }

    initwindow(900, 700, "Rectangle Shearing");

    // Coordinate axes
    setcolor(DARKGRAY);
    line(0, 350, 900, 350);
    line(450, 0, 450, 700);

    // Draw original rectangle
    setcolor(WHITE);

    for (int i = 0; i < 4; i++)
    {
        int j = (i + 1) % 4;

        line(450 + round(x[i]), 350 - round(y[i]),
             450 + round(x[j]), 350 - round(y[j]));
    }

    // Draw sheared rectangle
    setcolor(YELLOW);

    for (int i = 0; i < 4; i++)
    {
        int j = (i + 1) % 4;

        line(450 + round(X[i]), 350 - round(Y[i]),
             450 + round(X[j]), 350 - round(Y[j]));
    }

    // Labels
    setcolor(WHITE);
    outtextxy(10, 10, (char*)"White: Original Rectangle");

    setcolor(YELLOW);
    outtextxy(10, 30, (char*)"Yellow: Sheared Rectangle");

    getch();
    closegraph();

    return 0;
}
