
#include <bits/stdc++.h>
#include <graphics.h>
#include <conio.h>
using namespace std;

int main()
{
    double xmin, ymin, xmax, ymax;
    double x1[100], y1[100], x2[100], y2[100];
    double a[100], b[100], c[100], d[100];
    int status[100], n;

    cout << "Enter clipping window: ";
    cin >> xmin >> ymin >> xmax >> ymax;

    cout << "Enter number of lines: ";
    cin >> n;

    if (n < 1 || n > 100 || xmin >= xmax || ymin >= ymax)
    {
        cout << "Invalid input!";
        return 0;
    }

    for (int i = 0; i < n; i++)
    {
        cout << "\nEnter line " << i + 1 << ": ";
        cin >> x1[i] >> y1[i] >> x2[i] >> y2[i];

        a[i] = x1[i];
        b[i] = y1[i];
        c[i] = x2[i];
        d[i] = y2[i];

        int c1, c2, code;
        double x, y;
        bool first = true;

        while (true)
        {
            c1 = c2 = 0;

            if (x1[i] < xmin) c1 |= 1;
            if (x1[i] > xmax) c1 |= 2;
            if (y1[i] < ymin) c1 |= 4;
            if (y1[i] > ymax) c1 |= 8;

            if (x2[i] < xmin) c2 |= 1;
            if (x2[i] > xmax) c2 |= 2;
            if (y2[i] < ymin) c2 |= 4;
            if (y2[i] > ymax) c2 |= 8;

            if (first)
            {
                cout << "Region codes: " << bitset<4>(c1)
                     << " " << bitset<4>(c2) << endl;
                first = false;
            }

            if (c1 == 0 && c2 == 0)
            {
                status[i] = 1;
                break;
            }

            if (c1 & c2)
            {
                status[i] = 0;
                break;
            }

            code = (c1 != 0) ? c1 : c2;

            if (code & 8)
            {
                x = x1[i] + (x2[i] - x1[i]) *
                    (ymax - y1[i]) / (y2[i] - y1[i]);
                y = ymax;
            }
            else if (code & 4)
            {
                x = x1[i] + (x2[i] - x1[i]) *
                    (ymin - y1[i]) / (y2[i] - y1[i]);
                y = ymin;
            }
            else if (code & 2)
            {
                y = y1[i] + (y2[i] - y1[i]) *
                    (xmax - x1[i]) / (x2[i] - x1[i]);
                x = xmax;
            }
            else
            {
                y = y1[i] + (y2[i] - y1[i]) *
                    (xmin - x1[i]) / (x2[i] - x1[i]);
                x = xmin;
            }

            if (code == c1)
            {
                x1[i] = x;
                y1[i] = y;
            }
            else
            {
                x2[i] = x;
                y2[i] = y;
            }
        }

        if (status[i] == 0)
            cout << "Line " << i + 1 << ": REJECTED\n";
        else if (a[i] == x1[i] && b[i] == y1[i] &&
                 c[i] == x2[i] && d[i] == y2[i])
            cout << "Line " << i + 1 << ": ACCEPTED\n";
        else
            cout << "Line " << i + 1 << ": PARTIALLY CLIPPED\n";
    }

    initwindow(900, 700, "Cohen-Sutherland Clipping");

    // Coordinate axes
    setcolor(DARKGRAY);
    line(0, 350, 900, 350);
    line(450, 0, 450, 700);

    // Clipping window
    setcolor(WHITE);
    rectangle(450 + xmin, 350 - ymax,
              450 + xmax, 350 - ymin);

    for (int i = 0; i < n; i++)
    {
        // Original line
        setcolor(LIGHTGRAY);
        line(450 + a[i], 350 - b[i],
             450 + c[i], 350 - d[i]);

        // Clipped line
        if (status[i] == 1)
        {
            setcolor(YELLOW);
            line(450 + x1[i], 350 - y1[i],
                 450 + x2[i], 350 - y2[i]);
        }
    }

    getch();
    closegraph();

    return 0;
}
