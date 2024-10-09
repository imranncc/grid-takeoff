# Image preparation


## 50 · Check grayscale conversion before recognition

Risk. Converting to one channel can erase color distinctions.

Observation. Red and blue of equal intensity produce different luminance after enhancement.

[D14](decisions.md#d14) · [D17](decisions.md#d17)

## 51 · Measure the spread of two low-contrast labels

Risk. Grayscale alone would preserve the original interval.

Observation. The two input values 90 and 150 move to 60 and 180.

[D14](decisions.md#d14) · [D17](decisions.md#d17)

## 52 · Find where contrast clips distinguishable pixels

Risk. Increasing contrast can collapse two distinct bright labels.

Observation. Two highlight levels both become white after enhancement.

[D14](decisions.md#d14) · [D17](decisions.md#d17)
