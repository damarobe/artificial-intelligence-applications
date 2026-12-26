# Image Segmentation

**Interactive tutorial** · Lecture 10 · Approximately 35 minutes · 8 interactive visualizations, with quiz

A lightweight, hands-on tutorial on image segmentation for students: thresholding and Otsu, region growing, k-means colour clustering, morphology and counting, pixel classifiers, U-Net, IoU and Dice, with interactive demos and a quiz.

<a class="md-button md-button--primary" href="../apps/image-segmentation/index.html" target="_blank" rel="noopener">Launch the complete interactive tutorial ↗</a>

[Return to Lecture 10: Image Segmentation](../lectures/image-segmentation.md) · [Browse all tutorials](index.md)

!!! info "Runs in your browser"
    The tutorial opens as a standalone HTML page with its own controls, animations and figures. It does not need a Python backend. Use the full-page version for the best experience on mobile and desktop.

## Learning objectives

- What image segmentation is, and how it differs from classification and object detection.
- Classic methods: thresholding (with Otsu's method), region growing and k-means colour clustering.
- How to clean up a mask and count objects with morphology, even when they touch.
- How a model learns to segment from examples, and how the U-Net deep network works.
- How to measure quality with IoU and the Dice score , and why pixel accuracy can mislead.

## Interactive sections

- <a href="../apps/image-segmentation/index.html#s1" target="_blank" rel="noopener">What is image segmentation?</a>
- <a href="../apps/image-segmentation/index.html#s2" target="_blank" rel="noopener">The simplest method: thresholding</a>
- <a href="../apps/image-segmentation/index.html#s3" target="_blank" rel="noopener">Region growing: start from a seed</a>
- <a href="../apps/image-segmentation/index.html#s4" target="_blank" rel="noopener">Grouping colours: k-means clustering</a>
- <a href="../apps/image-segmentation/index.html#s5" target="_blank" rel="noopener">Cleaning up and counting objects</a>
- <a href="../apps/image-segmentation/index.html#s6" target="_blank" rel="noopener">Learning to segment from examples</a>
- <a href="../apps/image-segmentation/index.html#s7" target="_blank" rel="noopener">Deep learning: U-Net and friends</a>
- <a href="../apps/image-segmentation/index.html#s8" target="_blank" rel="noopener">How good is a segmentation?</a>
- <a href="../apps/image-segmentation/index.html#s9" target="_blank" rel="noopener">Check your understanding</a>
- <a href="../apps/image-segmentation/index.html#s10" target="_blank" rel="noopener">Summary</a>

## Related course concepts

[Image Segmentation](../concepts/image-segmentation.md), [Iou](../concepts/iou.md), [Dice](../concepts/dice.md)

## Try it in this lecture

??? example "Open an embedded preview"
    <iframe class="tutorial-frame" src="../apps/image-segmentation/index.html" title="Image Segmentation: interactive tutorial" loading="lazy"></iframe>

    If the embedded tutorial is too narrow, use the **Launch** button above to open it in a full browser tab.

<!-- BEGIN RELATED ANIMATIONS -->

## Short animations to watch

- [Computer Vision: How AI Sees an Image](../animations/computer-vision.md) · [▶ Play the film](../animations/apps/computer-vision/index.html)

<!-- END RELATED ANIMATIONS -->
