# DropTargetPopupShow Method (DragEventArgs, Rectangle)

| DropTargetPopupShow Method (DragEventArgs, Rectangle) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Shows the drop target popup centered in a rectangle.Namespace:[Spotfire.Dxp.Forms.Components](N_Spotfire_Dxp_Forms_Components.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void Show( DragEventArgs e, Rectangle bounds )
```

##### Parameters
eType:System.Windows.FormsDragEventArgsDrag event argument used to initialize the drop targets.boundsType:System.DrawingRectangleA rectangle in which the popup will be centered.
## Remarks

---
This method can be called multiple times, even if the drop target popup is already visible.

            Typically this method is called from theOnDragEnter(DragEventArgs)orOnDragOver(DragEventArgs)methods in the owning control.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DropTargetPopup Class](T_Spotfire_Dxp_Forms_Components_DropTargetPopup.md)Show Overload[Spotfire.Dxp.Forms.Components Namespace](N_Spotfire_Dxp_Forms_Components.md)