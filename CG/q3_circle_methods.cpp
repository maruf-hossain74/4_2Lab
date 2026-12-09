// Q3: Circle using (a) 8-way symmetry (b) polynomial (c) trigonometric method
#include <graphics.h>
#include <iostream>
#include <cmath>
using namespace std;

void plot(int x, int y, int color) {
    putpixel(320 + x, 240 - y, color);
}

void plot8(int xc, int yc, int x, int y, int color) {
    plot(xc + x, yc + y, color);
    plot(xc - x, yc + y, color);
    plot(xc + x, yc - y, color);
    plot(xc - x, yc - y, color);
    plot(xc + y, yc + x, color);
    plot(xc - y, yc + x, color);
    plot(xc + y, yc - x, color);
    plot(xc - y, yc - x, color);
}

// (a) calculate only 45 degrees, get the other 7 parts by symmetry
void symmetryCircle(int xc, int yc, int r) {
    for (float angle = 0; angle <= 45; angle += 0.1) {
        float t = angle * 3.14159265 / 180;
        plot8(xc, yc, round(r * cos(t)), round(r * sin(t)), WHITE);
    }
}

// (b) y = +/- sqrt(r*r - x*x)
void polynomialCircle(int xc, int yc, int r) {
    for (int x = -r; x <= r; x++) {
        int y = round(sqrt((double)(r * r - x * x)));
        plot(xc + x, yc + y, YELLOW);
        plot(xc + x, yc - y, YELLOW);
    }
}

// (c) x = r cos(t), y = r sin(t)
void trigCircle(int xc, int yc, int r) {
    for (float angle = 0; angle < 360; angle += 0.1) {
        float t = angle * 3.14159265 / 180;
        plot(xc + round(r * cos(t)), yc + round(r * sin(t)), GREEN);
    }
}

int main() {
    int xc, yc, r;
    cout << "Enter center (xc yc): ";
    cin >> xc >> yc;
    cout << "Enter radius: ";
    cin >> r;

    initwindow(640, 480);

    int choice;
    do {
        cout << "\n===== MENU =====\n";
        cout << "1. Eight-way symmetric point method\n";
        cout << "2. Second-order polynomial method\n";
        cout << "3. Trigonometric method\n";
        cout << "4. Enter new center and radius\n";
        cout << "5. Exit\n";
        cout << "Enter your choice: ";
        cin >> choice;

        if (choice >= 1 && choice <= 3) {
            cleardevice();
            if (choice == 1) {
                outtextxy(10, 10, (char*)"Eight-way symmetry");
                symmetryCircle(xc, yc, r);
            } else if (choice == 2) {
                outtextxy(10, 10, (char*)"Polynomial method");
                polynomialCircle(xc, yc, r);
            } else {
                outtextxy(10, 10, (char*)"Trigonometric method");
                trigCircle(xc, yc, r);
            }
        }
        else if (choice == 4) {
            cout << "Enter center (xc yc): ";
            cin >> xc >> yc;
            cout << "Enter radius: ";
            cin >> r;
        }
        else if (choice != 5) {
            cout << "Invalid choice, try again\n";
        }
    } while (choice != 5);

    closegraph();
    return 0;
}
