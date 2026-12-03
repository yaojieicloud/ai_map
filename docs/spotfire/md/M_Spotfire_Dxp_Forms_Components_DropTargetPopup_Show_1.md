# DropTargetPopupShow Method (DragEventArgs, Rectangle)

| DropTargetPopupShow Method (DragEventArgs, Rectangle) | Spotfire 15.1 API Reference |
| --- | --- |
Shows the drop target popup centered in a rectangle.Namespace:[Spotfire.Dxp.Forms.Components](N_Spotfire_Dxp_Forms_Components.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DropTargetPopup Class](T_Spotfire_Dxp_Forms_Components_DropTargetPopup.md)Show Overload[Spotfire.Dxp.Forms.Components Namespace](N_Spotfire_Dxp_Forms_Components.md)