# DragDropHelperDispatchDragOver Method

| DragDropHelperDispatchDragOver Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Method used to routeDragOverevents up in the view hierarchy.Namespace:[Spotfire.Dxp.Forms.Components](N_Spotfire_Dxp_Forms_Components.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DragDropHelper Class](T_Spotfire_Dxp_Forms_Components_DragDropHelper.md)[Spotfire.Dxp.Forms.Components Namespace](N_Spotfire_Dxp_Forms_Components.md)