# Tables regenerated from results/

BD-rate in %: negative = fewer bits than the anchor at equal quality. Each per-sequence value is followed by the overlapping quality range it was computed over; a VMAF range reaching above 99 is marked * (VMAF saturated, value not reliable).


## E1 runs (first FFmpeg build) against their repeat E1R (build of E2 and E3)

|                                     |   kbps_E1 |   kbps_E1R |   bytes E1R - E1 |   PSNR-YUV diff (dB) |   VMAF diff |
|:------------------------------------|----------:|-----------:|-----------------:|---------------------:|------------:|
| ('x265', 'medium', 'Beauty', 22)    | 74668.5   |  74668.8   |               16 |                    0 |           0 |
| ('x265', 'medium', 'Beauty', 27)    | 12950.4   |  12950.7   |               16 |                    0 |           0 |
| ('x265', 'medium', 'Beauty', 32)    |  5071.57  |   5071.81  |               16 |                    0 |           0 |
| ('x265', 'medium', 'Beauty', 37)    |  2445.07  |   2445.32  |               16 |                    0 |           0 |
| ('x265', 'medium', 'Bosphorus', 22) | 23115.4   |  23115.6   |               16 |                    0 |           0 |
| ('x265', 'medium', 'Bosphorus', 27) |  9305.81  |   9306.05  |               16 |                    0 |           0 |
| ('x265', 'medium', 'Bosphorus', 32) |  3844.88  |   3845.11  |               16 |                    0 |           0 |
| ('x265', 'medium', 'Bosphorus', 37) |  1658.33  |   1658.57  |               16 |                    0 |           0 |
| ('x265', 'medium', 'HoneyBee', 22)  |  9738.28  |   9738.52  |               16 |                    0 |           0 |
| ('x265', 'medium', 'HoneyBee', 27)  |  2505.18  |   2505.42  |               16 |                    0 |           0 |
| ('x265', 'medium', 'HoneyBee', 32)  |  1352.89  |   1353.13  |               16 |                    0 |           0 |
| ('x265', 'medium', 'HoneyBee', 37)  |   866.445 |    866.685 |               16 |                    0 |           0 |
| ('x265', 'medium', 'Jockey', 22)    | 18839.9   |  18840.1   |               16 |                    0 |           0 |
| ('x265', 'medium', 'Jockey', 27)    |  8064.1   |   8064.35  |               16 |                    0 |           0 |
| ('x265', 'medium', 'Jockey', 32)    |  4289.44  |   4289.69  |               16 |                    0 |           0 |
| ('x265', 'medium', 'Jockey', 37)    |  2434.12  |   2434.36  |               16 |                    0 |           0 |
| ('svtav1', '5', 'Beauty', 20)       | 60518     |  60518     |                0 |                    0 |           0 |
| ('svtav1', '5', 'Beauty', 35)       |  6219.42  |   6219.42  |                0 |                    0 |           0 |
| ('svtav1', '5', 'Beauty', 44)       |  2766.89  |   2766.89  |                0 |                    0 |           0 |
| ('svtav1', '5', 'Beauty', 54)       |  1130.38  |   1130.38  |                0 |                    0 |           0 |
| ('svtav1', '5', 'Bosphorus', 20)    | 21412     |  21412     |                0 |                    0 |           0 |
| ('svtav1', '5', 'Bosphorus', 35)    |  6168.02  |   6168.02  |                0 |                    0 |           0 |
| ('svtav1', '5', 'Bosphorus', 44)    |  2744.93  |   2744.93  |                0 |                    0 |           0 |
| ('svtav1', '5', 'Bosphorus', 54)    |  1131.73  |   1131.73  |                0 |                    0 |           0 |
| ('svtav1', '5', 'HoneyBee', 20)     |  6890.58  |   6890.58  |                0 |                    0 |           0 |
| ('svtav1', '5', 'HoneyBee', 35)     |  2307.15  |   2307.15  |                0 |                    0 |           0 |
| ('svtav1', '5', 'HoneyBee', 44)     |  1289.71  |   1289.71  |                0 |                    0 |           0 |
| ('svtav1', '5', 'HoneyBee', 54)     |   661.08  |    661.08  |                0 |                    0 |           0 |
| ('svtav1', '5', 'Jockey', 20)       | 21334.7   |  21334.7   |                0 |                    0 |           0 |
| ('svtav1', '5', 'Jockey', 35)       |  6421.52  |   6421.52  |                0 |                    0 |           0 |
| ('svtav1', '5', 'Jockey', 44)       |  3259.68  |   3259.68  |                0 |                    0 |           0 |
| ('svtav1', '5', 'Jockey', 54)       |  1530.62  |   1530.62  |                0 |                    0 |           0 |



## x265: E1 and E1R bitstreams identical once the SEI is removed? 16 of 16

|                   | same_pictures   |   sei_bytes_E1 |   sei_bytes_E1R |
|:------------------|:----------------|---------------:|----------------:|
| ('Beauty', 22)    | True            |           2282 |            2298 |
| ('Beauty', 27)    | True            |           2282 |            2298 |
| ('Beauty', 32)    | True            |           2282 |            2298 |
| ('Beauty', 37)    | True            |           2282 |            2298 |
| ('Bosphorus', 22) | True            |           2282 |            2298 |
| ('Bosphorus', 27) | True            |           2282 |            2298 |
| ('Bosphorus', 32) | True            |           2282 |            2298 |
| ('Bosphorus', 37) | True            |           2282 |            2298 |
| ('HoneyBee', 22)  | True            |           2282 |            2298 |
| ('HoneyBee', 27)  | True            |           2282 |            2298 |
| ('HoneyBee', 32)  | True            |           2282 |            2298 |
| ('HoneyBee', 37)  | True            |           2282 |            2298 |
| ('Jockey', 22)    | True            |           2282 |            2298 |
| ('Jockey', 27)    | True            |           2282 |            2298 |
| ('Jockey', 32)    | True            |           2282 |            2298 |
| ('Jockey', 37)    | True            |           2282 |            2298 |



## BD-rate of the repeat E1R against E1, same encoder and preset (0 = same result)

| compared               |   PSNR-Y % |   PSNR-YUV % |   VMAF % |   sequences |
|:-----------------------|-----------:|-------------:|---------:|------------:|
| x265 medium: E1R vs E1 |       0.01 |         0.01 |     0.01 |           4 |
| svtav1 5: E1R vs E1    |       0    |         0    |     0    |           4 |



## Reproduction: against HM 16.22 (paper Fig. 1: VVenC 1.0.0 medium ≈ -37 %) (mean of the sequences)

| compared            |   PSNR-Y % |   PSNR-YUV % |   VMAF % |   sequences |
|:--------------------|-----------:|-------------:|---------:|------------:|
| VVenC medium        |     -31.6  |       -33.94 |   -33.87 |           4 |
| VVenC medium GOP 16 |     -33.2  |       -35.22 |   -35.74 |           4 |
| x265 medium         |      66.26 |        72.42 |    53.94 |           4 |
| SVT-AV1 preset 5    |       0.44 |        -4.19 |    -3.41 |           4 |



## Reproduction: against HM 16.22 (paper Fig. 1: VVenC 1.0.0 medium ≈ -37 %) (per sequence, with ranges)

|                                      |   PSNR-Y % | PSNR-Y range   |   PSNR-YUV % | PSNR-YUV range   |   VMAF % | VMAF range   |
|:-------------------------------------|-----------:|:---------------|-------------:|:-----------------|---------:|:-------------|
| ('VVenC medium', 'Beauty')           |     -32.75 | 36.66-39.45    |       -34.81 | 37.48-39.71      |   -37.34 | 56.89-88.13  |
| ('VVenC medium', 'Bosphorus')        |     -26.64 | 37.23-43.47    |       -35.46 | 38.90-44.29      |   -29.09 | 71.98-93.23  |
| ('VVenC medium', 'HoneyBee')         |     -37.55 | 39.96-42.75    |       -35.4  | 40.05-43.13      |   -40.13 | 81.93-92.23  |
| ('VVenC medium', 'Jockey')           |     -29.47 | 37.99-43.31    |       -30.07 | 38.84-43.71      |   -28.91 | 82.21-99.87* |
| ('VVenC medium GOP 16', 'Beauty')    |     -34.04 | 36.61-39.46    |       -35.63 | 37.43-39.71      |   -37.78 | 56.38-88.13  |
| ('VVenC medium GOP 16', 'Bosphorus') |     -27.66 | 37.26-43.47    |       -36.12 | 38.93-44.29      |   -29.78 | 71.71-93.23  |
| ('VVenC medium GOP 16', 'HoneyBee')  |     -38.81 | 40.00-42.75    |       -36.44 | 40.08-43.13      |   -42.23 | 82.29-92.23  |
| ('VVenC medium GOP 16', 'Jockey')    |     -32.3  | 38.08-43.31    |       -32.69 | 38.92-43.71      |   -33.15 | 83.34-99.88* |
| ('x265 medium', 'Beauty')            |      69.28 | 37.11-39.59    |        80.82 | 37.73-39.82      |    39.83 | 63.80-88.13  |
| ('x265 medium', 'Bosphorus')         |      65.85 | 36.68-43.47    |        72.28 | 38.01-44.29      |    51.12 | 68.93-93.23  |
| ('x265 medium', 'HoneyBee')          |      49.19 | 38.71-42.75    |        50.61 | 38.94-43.13      |    56.27 | 75.11-92.23  |
| ('x265 medium', 'Jockey')            |      80.74 | 37.78-43.31    |        85.96 | 38.61-43.71      |    68.54 | 82.37-99.93* |
| ('SVT-AV1 preset 5', 'Beauty')       |      -7.04 | 37.01-39.59    |        -9.73 | 37.74-39.82      |     0.58 | 58.88-88.13  |
| ('SVT-AV1 preset 5', 'Bosphorus')    |       1.65 | 37.18-43.47    |       -11.63 | 38.84-44.29      |    -3.54 | 71.63-93.23  |
| ('SVT-AV1 preset 5', 'HoneyBee')     |     -10.92 | 39.48-42.75    |       -12.04 | 39.69-43.13      |   -19.45 | 80.12-92.23  |
| ('SVT-AV1 preset 5', 'Jockey')       |      18.07 | 38.25-43.31    |        16.64 | 39.02-43.71      |     8.77 | 83.55-99.93* |



## E1: three encoders against x265 medium (mean of the sequences)

| compared         |   PSNR-Y % |   PSNR-YUV % |   VMAF % |   sequences |
|:-----------------|-----------:|-------------:|---------:|------------:|
| SVT-AV1 preset 5 |     -39.2  |       -43.92 |   -36.64 |           4 |
| VVenC medium     |     -59.34 |       -61.96 |   -57.74 |           4 |



## E1: three encoders against x265 medium (per sequence, with ranges)

|                                   |   PSNR-Y % | PSNR-Y range   |   PSNR-YUV % | PSNR-YUV range   |   VMAF % | VMAF range   |
|:----------------------------------|-----------:|:---------------|-------------:|:-----------------|---------:|:-------------|
| ('SVT-AV1 preset 5', 'Beauty')    |     -43.08 | 37.11-40.21    |       -47.86 | 37.74-40.39      |   -26.12 | 63.80-90.13  |
| ('SVT-AV1 preset 5', 'Bosphorus') |     -38.3  | 37.18-43.86    |       -48.44 | 38.84-44.58      |   -35.19 | 71.63-94.34  |
| ('SVT-AV1 preset 5', 'HoneyBee')  |     -41.25 | 39.48-42.79    |       -42.42 | 39.69-43.16      |   -50.18 | 80.12-92.63  |
| ('SVT-AV1 preset 5', 'Jockey')    |     -34.19 | 38.25-43.48    |       -36.95 | 39.02-43.86      |   -35.05 | 83.55-99.93* |
| ('VVenC medium', 'Beauty')        |     -61.2  | 37.11-39.45    |       -64.7  | 37.73-39.71      |   -57.04 | 63.80-88.81  |
| ('VVenC medium', 'Bosphorus')     |     -55.78 | 37.23-43.86    |       -62.57 | 38.90-44.58      |   -52.65 | 71.98-94.02  |
| ('VVenC medium', 'HoneyBee')      |     -59.29 | 39.96-42.79    |       -58.06 | 40.05-43.16      |   -63.37 | 81.93-92.63  |
| ('VVenC medium', 'Jockey')        |     -61.11 | 37.99-43.48    |       -62.5  | 38.84-43.86      |   -57.89 | 82.37-99.87* |



## E2: one preset step, against x265 medium (mean of the sequences)

| compared         |   PSNR-Y % |   PSNR-YUV % |   VMAF % |   sequences |
|:-----------------|-----------:|-------------:|---------:|------------:|
| x265 slow        |      -9.68 |        -7.88 |   -19.8  |           4 |
| SVT-AV1 preset 5 |     -39.2  |       -43.92 |   -36.64 |           4 |
| SVT-AV1 preset 4 |     -41.36 |       -45.96 |   -38.8  |           4 |
| VVenC medium     |     -59.34 |       -61.96 |   -57.74 |           4 |
| VVenC fast       |     -53.5  |       -56.12 |   -51.78 |           4 |



## E2: one preset step, against x265 medium (per sequence, with ranges)

|                                   |   PSNR-Y % | PSNR-Y range   |   PSNR-YUV % | PSNR-YUV range   |   VMAF % | VMAF range   |
|:----------------------------------|-----------:|:---------------|-------------:|:-----------------|---------:|:-------------|
| ('x265 slow', 'Beauty')           |     -18.21 | 37.31-40.21    |       -17.85 | 37.88-40.39      |   -27.15 | 67.80-90.69  |
| ('x265 slow', 'Bosphorus')        |      -9.31 | 37.02-43.86    |        -5.95 | 38.20-44.58      |   -19.64 | 72.78-94.34  |
| ('x265 slow', 'HoneyBee')         |      -2.32 | 38.82-42.79    |        -0.1  | 38.97-43.16      |   -16.45 | 76.99-92.63  |
| ('x265 slow', 'Jockey')           |      -8.9  | 38.22-43.48    |        -7.61 | 38.93-43.86      |   -15.98 | 86.42-99.93* |
| ('SVT-AV1 preset 5', 'Beauty')    |     -43.08 | 37.11-40.21    |       -47.86 | 37.74-40.39      |   -26.12 | 63.80-90.13  |
| ('SVT-AV1 preset 5', 'Bosphorus') |     -38.3  | 37.18-43.86    |       -48.44 | 38.84-44.58      |   -35.19 | 71.63-94.34  |
| ('SVT-AV1 preset 5', 'HoneyBee')  |     -41.25 | 39.48-42.79    |       -42.42 | 39.69-43.16      |   -50.18 | 80.12-92.63  |
| ('SVT-AV1 preset 5', 'Jockey')    |     -34.19 | 38.25-43.48    |       -36.95 | 39.02-43.86      |   -35.05 | 83.55-99.93* |
| ('SVT-AV1 preset 4', 'Beauty')    |     -45.66 | 37.11-40.21    |       -50.16 | 37.79-40.39      |   -27.92 | 63.80-90.31  |
| ('SVT-AV1 preset 4', 'Bosphorus') |     -39.4  | 37.23-43.86    |       -49.55 | 38.88-44.58      |   -36.54 | 71.86-94.34  |
| ('SVT-AV1 preset 4', 'HoneyBee')  |     -42.33 | 39.51-42.79    |       -43.42 | 39.72-43.16      |   -51.56 | 80.25-92.63  |
| ('SVT-AV1 preset 4', 'Jockey')    |     -38.03 | 38.44-43.48    |       -40.7  | 39.19-43.86      |   -39.2  | 84.57-99.93* |
| ('VVenC medium', 'Beauty')        |     -61.2  | 37.11-39.45    |       -64.7  | 37.73-39.71      |   -57.04 | 63.80-88.81  |
| ('VVenC medium', 'Bosphorus')     |     -55.78 | 37.23-43.86    |       -62.57 | 38.90-44.58      |   -52.65 | 71.98-94.02  |
| ('VVenC medium', 'HoneyBee')      |     -59.29 | 39.96-42.79    |       -58.06 | 40.05-43.16      |   -63.37 | 81.93-92.63  |
| ('VVenC medium', 'Jockey')        |     -61.11 | 37.99-43.48    |       -62.5  | 38.84-43.86      |   -57.89 | 82.37-99.87* |
| ('VVenC fast', 'Beauty')          |     -57.18 | 37.11-39.41    |       -60.8  | 37.73-39.68      |   -53.38 | 63.80-88.60  |
| ('VVenC fast', 'Bosphorus')       |     -51.81 | 36.98-43.83    |       -58.7  | 38.63-44.58      |   -48.21 | 70.62-93.82  |
| ('VVenC fast', 'HoneyBee')        |     -55.67 | 39.77-42.79    |       -54.57 | 39.88-43.16      |   -60.49 | 81.42-92.63  |
| ('VVenC fast', 'Jockey')          |     -49.32 | 37.78-43.48    |       -50.4  | 38.61-43.86      |   -45.03 | 82.37-99.87* |



## E2: VVenC against the stronger anchor x265 slow (mean of the sequences)

| compared     |   PSNR-Y % |   PSNR-YUV % |   VMAF % |   sequences |
|:-------------|-----------:|-------------:|---------:|------------:|
| VVenC medium |     -55.58 |       -59.17 |   -47.44 |           4 |
| VVenC fast   |     -49.34 |       -53.07 |   -40.41 |           4 |



## E2: VVenC against the stronger anchor x265 slow (per sequence, with ranges)

|                               |   PSNR-Y % | PSNR-Y range   |   PSNR-YUV % | PSNR-YUV range   |   VMAF % | VMAF range   |
|:------------------------------|-----------:|:---------------|-------------:|:-----------------|---------:|:-------------|
| ('VVenC medium', 'Beauty')    |     -55.13 | 37.31-39.45    |       -59.04 | 37.88-39.71      |   -43.57 | 67.80-88.81  |
| ('VVenC medium', 'Bosphorus') |     -51.13 | 37.23-43.97    |       -59.84 | 38.90-44.92      |   -41.06 | 72.78-94.02  |
| ('VVenC medium', 'HoneyBee')  |     -58.56 | 39.96-42.90    |       -58.2  | 40.05-43.24      |   -55.71 | 81.93-93.70  |
| ('VVenC medium', 'Jockey')    |     -57.49 | 38.22-43.69    |       -59.59 | 38.93-44.03      |   -49.43 | 86.42-99.87* |
| ('VVenC fast', 'Beauty')      |     -50.64 | 37.31-39.41    |       -54.67 | 37.88-39.68      |   -39.32 | 67.80-88.60  |
| ('VVenC fast', 'Bosphorus')   |     -46.87 | 37.02-43.83    |       -55.87 | 38.63-44.88      |   -35.52 | 72.78-93.82  |
| ('VVenC fast', 'HoneyBee')    |     -55.02 | 39.77-42.90    |       -54.83 | 39.88-43.24      |   -52.48 | 81.42-93.70  |
| ('VVenC fast', 'Jockey')      |     -44.84 | 38.22-43.63    |       -46.9  | 38.93-44.03      |   -34.32 | 86.42-99.87* |



## E2: what one preset step changes (mean)

| compared              |   PSNR-Y % |   PSNR-YUV % |   VMAF % |   sequences |
|:----------------------|-----------:|-------------:|---------:|------------:|
| x265: medium -> slow  |      -9.68 |        -7.88 |   -19.8  |           4 |
| SVT-AV1: 5 -> 4       |      -3.57 |        -3.67 |    -3.57 |           4 |
| VVenC: medium -> fast |      14.16 |        14.94 |    13.86 |           4 |



## Control: VVenC GOP 16 against GOP 32 (mean of the sequences)

| compared            |   PSNR-Y % |   PSNR-YUV % |   VMAF % |   sequences |
|:--------------------|-----------:|-------------:|---------:|------------:|
| VVenC medium GOP 16 |      -2.23 |        -1.87 |     -2.6 |           4 |



## Control: VVenC GOP 16 against GOP 32 (per sequence, with ranges)

|                                      |   PSNR-Y % | PSNR-Y range   |   PSNR-YUV % | PSNR-YUV range   |   VMAF % | VMAF range   |
|:-------------------------------------|-----------:|:---------------|-------------:|:-----------------|---------:|:-------------|
| ('VVenC medium GOP 16', 'Beauty')    |      -1.96 | 36.66-39.45    |        -1.38 | 37.48-39.71      |    -0.81 | 56.89-88.81  |
| ('VVenC medium GOP 16', 'Bosphorus') |      -1.36 | 37.26-43.97    |        -1    | 38.93-45.02      |    -1.09 | 71.98-94.02  |
| ('VVenC medium GOP 16', 'HoneyBee')  |      -1.81 | 40.00-43.25    |        -1.58 | 40.08-43.69      |    -2.86 | 82.29-94.03  |
| ('VVenC medium GOP 16', 'Jockey')    |      -3.8  | 38.08-43.69    |        -3.51 | 38.92-44.11      |    -5.64 | 83.34-99.87* |



## E3 ablation: extra bits when one x265 tool is changed (positive = the tool saves bits) (mean of the sequences)

| compared          |   PSNR-Y % |   PSNR-YUV % |   VMAF % |   sequences |
|:------------------|-----------:|-------------:|---------:|------------:|
| no-deblock        |       6.11 |         5.58 |     4.13 |           4 |
| no-sao            |      34.37 |        38.86 |    -8.3  |           4 |
| no-deblock-no-sao |      59.1  |        63.33 |    -6.4  |           4 |
| bframes3          |      -5.53 |        -4.55 |    -5.73 |           4 |
| bframes0          |      13.24 |        17.96 |     6.46 |           4 |



## E3 ablation: extra bits when one x265 tool is changed (positive = the tool saves bits) (per sequence, with ranges)

|                                    |   PSNR-Y % | PSNR-Y range   |   PSNR-YUV % | PSNR-YUV range   |   VMAF % | VMAF range   |
|:-----------------------------------|-----------:|:---------------|-------------:|:-----------------|---------:|:-------------|
| ('no-deblock', 'Beauty')           |       9.33 | 37.11-40.18    |         8.57 | 37.73-40.37      |     2.93 | 63.80-90.69  |
| ('no-deblock', 'Bosphorus')        |       4.13 | 36.68-43.80    |         3.5  | 38.01-44.54      |     4.63 | 68.93-94.22  |
| ('no-deblock', 'HoneyBee')         |       3.84 | 38.71-42.76    |         3.62 | 38.94-43.14      |     4.08 | 74.95-92.50  |
| ('no-deblock', 'Jockey')           |       7.15 | 37.78-43.42    |         6.63 | 38.61-43.81      |     4.88 | 82.37-99.93* |
| ('no-sao', 'Beauty')               |     109.85 | 37.11-39.82    |       129.75 | 37.73-39.99      |    -7.43 | 64.11-90.69  |
| ('no-sao', 'Bosphorus')            |       6.45 | 36.68-43.57    |         5.39 | 38.01-44.33      |    -6.16 | 69.68-94.34  |
| ('no-sao', 'HoneyBee')             |       9.65 | 38.71-42.11    |         9.19 | 38.94-42.55      |   -15.21 | 75.53-92.63  |
| ('no-sao', 'Jockey')               |      11.52 | 37.78-42.95    |        11.13 | 38.61-43.36      |    -4.42 | 82.91-99.93* |
| ('no-deblock-no-sao', 'Beauty')    |     178.47 | 37.11-39.71    |       200.45 | 37.73-39.90      |    -6.63 | 63.87-90.69  |
| ('no-deblock-no-sao', 'Bosphorus') |      15.19 | 36.68-43.41    |        12.69 | 38.01-44.21      |    -2.93 | 69.39-94.34  |
| ('no-deblock-no-sao', 'HoneyBee')  |      18.41 | 38.71-42.01    |        17.58 | 38.94-42.46      |   -14.24 | 75.43-92.63  |
| ('no-deblock-no-sao', 'Jockey')    |      24.33 | 37.78-42.80    |        22.61 | 38.61-43.24      |    -1.81 | 82.37-99.93* |
| ('bframes3', 'Beauty')             |      -8.64 | 37.23-40.21    |        -8.97 | 37.83-40.39      |    -6.89 | 64.48-90.69  |
| ('bframes3', 'Bosphorus')          |      -6.97 | 36.80-43.86    |        -5    | 38.09-44.58      |    -7.26 | 69.84-94.34  |
| ('bframes3', 'HoneyBee')           |       3.08 | 38.71-42.79    |         5    | 38.94-43.16      |     2.23 | 75.41-92.63  |
| ('bframes3', 'Jockey')             |      -9.6  | 37.97-43.48    |        -9.23 | 38.75-43.86      |   -11.01 | 83.48-99.93* |
| ('bframes0', 'Beauty')             |      -5.28 | 37.35-40.21    |        -5.5  | 37.91-40.39      |    -9.08 | 67.00-90.69  |
| ('bframes0', 'Bosphorus')          |      25.28 | 36.68-43.86    |        35.45 | 38.01-44.58      |    16.48 | 70.05-94.34  |
| ('bframes0', 'HoneyBee')           |      34.03 | 38.71-42.79    |        41.88 | 38.94-43.16      |    25.08 | 74.95-92.63  |
| ('bframes0', 'Jockey')             |      -1.09 | 38.05-43.48    |         0    | 38.80-43.86      |    -6.64 | 84.47-99.93* |



## E3 ablation (median of the sequences; used in the paper because of the Beauty outlier)

| compared          |   PSNR-Y % |   PSNR-YUV % |   VMAF % |
|:------------------|-----------:|-------------:|---------:|
| no-deblock        |       5.64 |         5.12 |     4.36 |
| no-sao            |      10.58 |        10.16 |    -6.8  |
| no-deblock-no-sao |      21.37 |        20.1  |    -4.78 |
| bframes3          |      -7.8  |        -6.98 |    -7.07 |
| bframes0          |      12.1  |        17.73 |     4.92 |



## Encoding time, one session (1 session id), QP 32

|                                         |   mean s/frame |   min |   max |   runs |   x x265 medium |
|:----------------------------------------|---------------:|------:|------:|-------:|----------------:|
| ('x265', 'medium', 'baseline')          |          0.235 | 0.223 | 0.249 |      4 |            1    |
| ('x265', 'slow', 'baseline')            |          0.658 | 0.63  | 0.69  |      4 |            2.8  |
| ('svtav1', '5', 'baseline')             |          0.257 | 0.246 | 0.268 |      4 |            1.09 |
| ('svtav1', '4', 'baseline')             |          0.348 | 0.306 | 0.39  |      4 |            1.48 |
| ('vvenc', 'medium', 'baseline')         |          2.573 | 2.446 | 2.706 |      4 |           10.95 |
| ('vvenc', 'fast', 'baseline')           |          0.982 | 0.907 | 1.093 |      4 |            4.18 |
| ('x265', 'medium', 'no-deblock')        |          0.22  | 0.185 | 0.251 |      4 |            0.94 |
| ('x265', 'medium', 'no-sao')            |          0.203 | 0.181 | 0.252 |      4 |            0.86 |
| ('x265', 'medium', 'no-deblock-no-sao') |          0.199 | 0.184 | 0.239 |      4 |            0.85 |
| ('x265', 'medium', 'bframes3')          |          0.211 | 0.181 | 0.253 |      4 |            0.9  |
| ('x265', 'medium', 'bframes0')          |          0.198 | 0.155 | 0.236 |      4 |            0.84 |



## SEI bytes per bitstream, by encoder

| encoder   |   min |   max |   count |   runs without a check |
|:----------|------:|------:|--------:|-----------------------:|
| x265      |  2288 |  2301 |     112 |                      0 |
| vvenc     |     0 |     0 |      48 |                      0 |
| hm        |     0 |     0 |      16 |                      0 |



## Check: BD-rate with the SEI bytes removed from the bit rate

| comparison                          |   PSNR-Y % (mean), as reported |   PSNR-Y % (mean), without SEI |   PSNR-YUV % (median), as reported |   PSNR-YUV % (median), without SEI |   VMAF % (median), as reported |   VMAF % (median), without SEI |
|:------------------------------------|-------------------------------:|-------------------------------:|-----------------------------------:|-----------------------------------:|-------------------------------:|-------------------------------:|
| VVenC medium vs HM 16.22            |                         -31.6  |                         -31.6  |                             -35.11 |                             -35.11 |                         -33.22 |                         -33.22 |
| x265 medium vs HM 16.22             |                          66.26 |                          64.42 |                              76.55 |                              75.31 |                          53.7  |                          50.99 |
| VVenC medium vs x265 medium         |                         -59.34 |                         -58.94 |                             -62.53 |                             -62.29 |                         -57.47 |                         -57.1  |
| VVenC fast vs x265 slow             |                         -49.34 |                         -48.84 |                             -54.75 |                             -54.17 |                         -37.42 |                         -36.86 |
| E3 no-deblock vs x265 medium        |                           6.11 |                           6.17 |                               5.12 |                               5.18 |                           4.36 |                           4.43 |
| E3 no-sao vs x265 medium            |                          34.37 |                          34.5  |                              10.16 |                              10.24 |                          -6.79 |                          -6.83 |
| E3 no-deblock-no-sao vs x265 medium |                          59.1  |                          59.45 |                              20.09 |                              20.32 |                          -4.78 |                          -4.8  |
| E3 bframes3 vs x265 medium          |                          -5.53 |                          -5.56 |                              -6.99 |                              -7.02 |                          -7.07 |                          -7.12 |
| E3 bframes0 vs x265 medium          |                          13.24 |                          13.44 |                              17.73 |                              17.88 |                           4.92 |                           4.98 |



## Encoding time of all reported runs (Colab, 2 threads; decoding and measuring not included)

|                   |   runs |   encoding hours |
|:------------------|-------:|-----------------:|
| ('E1R', 'x265')   |     16 |             0.06 |
| ('E1R', 'svtav1') |     16 |             0.04 |
| ('E1', 'vvenc')   |     16 |             0.81 |
| ('E2', 'x265')    |     16 |             0.24 |
| ('E2', 'svtav1')  |     16 |             0.09 |
| ('E2', 'vvenc')   |     16 |             0.34 |
| ('E3', 'x265')    |     80 |             0.4  |
| ('CTRL', 'vvenc') |     16 |             0.82 |
| ('CTRL', 'hm')    |     14 |            17.05 |
| ('all', '')       |    206 |            19.85 |

