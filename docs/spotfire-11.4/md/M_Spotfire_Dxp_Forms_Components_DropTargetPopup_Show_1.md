# DropTargetPopupShow Method (DragEventArgs, Rectangle)

| DropTargetPopupShow Method (DragEventArgs, Rectangle) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Shows the drop target popup centered in a rectangle.Namespace:[Spotfire.Dxp.Forms.Components](N_Spotfire_Dxp_Forms_Components.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DropTargetPopup Class](T_Spotfire_Dxp_Forms_Components_DropTargetPopup.md)Show Overload[Spotfire.Dxp.Forms.Components Namespace](N_Spotfire_Dxp_Forms_Components.md)