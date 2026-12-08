#include <bits/stdc++.h>
#include <graphics.h>
using namespace std;

int main()
{
    int xc, yc, r, choice;

    cout << "1. Symmetric Point Method\n";
    cout << "2. Second-Order Polynomial Method\n";
    cout << "3. Trigonometric Method\n";
    cout << "Enter choice: ";
    cin >> choice;

    cout << "Enter center (xc yc): ";
    cin >> xc >> yc;

    cout << "Enter radius: ";
    cin >> r;

    if (r <= 0 || choice < 1 || choice > 3)
    {
        cout << "Invalid input!";
        return 0;
    }

    initwindow(800, 600, "Circle Drawing");

    // Draw coordinate axes
    setcolor(WHITE);
    line(0, 300, 800, 300);
    line(400, 0, 400, 600);

    setcolor(YELLOW);

    if (choice == 1)
    {
        // Eight-Way Symmetric Point Method
        for (int x = 0; x <= r / sqrt(2); x++)
        {
            int y = round(sqrt(r * r - x * x));

            putpixel(400 + xc + x, 300 - yc - y, YELLOW);
            putpixel(400 + xc - x, 300 - yc - y, YELLOW);
            putpixel(400 + xc + x, 300 - yc + y, YELLOW);
            putpixel(400 + xc - x, 300 - yc + y, YELLOW);

            putpixel(400 + xc + y, 300 - yc - x, YELLOW);
            putpixel(400 + xc - y, 300 - yc - x, YELLOW);
            putpixel(400 + xc + y, 300 - yc + x, YELLOW);
            putpixel(400 + xc - y, 300 - yc + x, YELLOW);
        }
    }
    else if (choice == 2)
    {
        // Second-Order Polynomial Method
        for (int x = -r; x <= r; x++)
        {
            int y = round(sqrt(r * r - x * x));

            putpixel(400 + xc + x, 300 - yc - y, YELLOW);
            putpixel(400 + xc + x, 300 - yc + y, YELLOW);
        }
    }
    else if (choice == 3)
    {
        // Trigonometric Method
        for (int angle = 0; angle <= 360; angle++)
        {
            double rad = angle * 3.14159265 / 180;

            int x = round(r * cos(rad));
            int y = round(r * sin(rad));

            putpixel(400 + xc + x, 300 - yc - y, YELLOW);
        }
    }

    getch();
    closegraph();

    return 0;
}
