# DragDropHelperDispatchDragOver Method

| DragDropHelperDispatchDragOver Method | Spotfire 15.1 API Reference |
| --- | --- |
Method used to routeDragOverevents up in the view hierarchy.Namespace:[Spotfire.Dxp.Forms.Components](N_Spotfire_Dxp_Forms_Components.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static void DispatchDragOver( Control control, DragEventArgs e )
```

##### Parameters
controlType:System.Windows.FormsControlOriginating control.eType:System.Windows.FormsDragEventArgsThe event arguments to route.
## Remarks

---
The main purpose of this method is to make it possible for controls that

            support drag and drop to route file drag and drop events to the main application UI.
A control that supports drag and drop should use this method to dispatch drag over events when it is not interesting in receiveing the drop event itself.

This method should be used in conjunction with the method.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DragDropHelper Class](T_Spotfire_Dxp_Forms_Components_DragDropHelper.md)[Spotfire.Dxp.Forms.Components Namespace](N_Spotfire_Dxp_Forms_Components.md)