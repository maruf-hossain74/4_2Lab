// Q14: Wireframe sphere, ellipsoid and paraboloid (orthographic projection)
#include <graphics.h>
#include <iostream>
#include <cmath>
using namespace std;

const double PI = 3.14159265358979;

// view the object turned by 30 degrees and tilted by 20 degrees
void project(double x, double y, double z, int &sx, int &sy) {
    double a = 30 * PI / 180, b = 20 * PI / 180;
    double xr = x * cos(a) - y * sin(a);
    double depth = x * sin(a) + y * cos(a);
    double up = z * cos(b) + depth * sin(b);
    sx = 320 + round(xr);
    sy = 240 - round(up);
}

// type: 1 = sphere/ellipsoid, 2 = paraboloid
void point(int type, double a, double b, double c,
           double phi, double theta, int &sx, int &sy) {
    double p = phi * PI / 180;
    double t = theta * PI / 180;
    double x, y, z;
    if (type == 1) {
        x = a * cos(p) * cos(t);
        y = b * cos(p) * sin(t);
        z = c * sin(p);
    } else {
        x = a * tan(p) * cos(t);
        y = b * tan(p) * sin(t);
        z = c * tan(p) * tan(p) - c / 2;
    }
    project(x, y, z, sx, sy);
}

void wireframe(int type, double a, double b, double c,
               int phiStart, int phiEnd, int phiStep) {
    int x1, y1, x2, y2;

    // circles of constant phi
    for (int phi = phiStart; phi <= phiEnd; phi += phiStep)
        for (int theta = 0; theta < 360; theta += 5) {
            point(type, a, b, c, phi, theta, x1, y1);
            point(type, a, b, c, phi, theta + 5, x2, y2);
            line(x1, y1, x2, y2);
        }

    // curves of constant theta
    for (int theta = 0; theta < 360; theta += 20)
        for (int phi = phiStart; phi < phiEnd; phi += 5) {
            point(type, a, b, c, phi, theta, x1, y1);
            point(type, a, b, c, phi + 5, theta, x2, y2);
            line(x1, y1, x2, y2);
        }
}

int main() {
    initwindow(640, 480);

    int choice;
    do {
        cout << "\n===== MENU =====\n";
        cout << "1. Sphere\n";
        cout << "2. Ellipsoid\n";
        cout << "3. Paraboloid\n";
        cout << "4. Exit\n";
        cout << "Enter your choice: ";
        cin >> choice;

        if (choice == 1) {
            double r;
            cout << "Sphere radius (e.g. 150): ";
            cin >> r;
            cleardevice();
            outtextxy(10, 10, (char*)"Sphere");
            wireframe(1, r, r, r, -90, 90, 15);
        }
        else if (choice == 2) {
            double a, b, c;
            cout << "Ellipsoid radii a b c (e.g. 200 120 100): ";
            cin >> a >> b >> c;
            cleardevice();
            outtextxy(10, 10, (char*)"Ellipsoid");
            wireframe(1, a, b, c, -90, 90, 15);
        }
        else if (choice == 3) {
            double pa, pb, h;
            cout << "Paraboloid a b height (e.g. 150 150 200): ";
            cin >> pa >> pb >> h;
            cleardevice();
            outtextxy(10, 10, (char*)"Paraboloid");
            wireframe(2, pa, pb, h, 0, 45, 5);
        }
        else if (choice != 4) {
            cout << "Invalid choice, try again\n";
        }
    } while (choice != 4);

    closegraph();
    return 0;
}
