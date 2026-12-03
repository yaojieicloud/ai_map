# DropTargetPopupEventArgs Class

| DropTargetPopupEventArgs Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Event data for events raised by the[DropTargetPopup](T_Spotfire_Dxp_Forms_Components_DropTargetPopup.md)and[DropTargetPopupItem](T_Spotfire_Dxp_Forms_Components_DropTargetPopupItem.md)classes.
## Inheritance Hierarchy

---
SystemObjectSystemEventArgsSystem.Windows.FormsDragEventArgsSpotfire.Dxp.Forms.ComponentsDropTargetPopupEventArgsNamespace:[Spotfire.Dxp.Forms.Components](N_Spotfire_Dxp_Forms_Components.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class DropTargetPopupEventArgs : DragEventArgs
```

The DropTargetPopupEventArgs type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | AllowedEffect | Gets which drag-and-drop operations are allowed by the originator (or source) of the drag event.(Inherited fromDragEventArgs.) |
|   | Data | Gets the IDataObject that contains the data associated with this event.(Inherited fromDragEventArgs.) |
|   | Effect | Gets or sets the target drop effect in a drag-and-drop operation.(Inherited fromDragEventArgs.) |
|   | KeyState | Gets the current state of the SHIFT, CTRL, and ALT keys, as well as the state of the mouse buttons.(Inherited fromDragEventArgs.) |
|   | X | Gets the x-coordinate of the mouse pointer, in screen coordinates.(Inherited fromDragEventArgs.) |
|   | Y | Gets the y-coordinate of the mouse pointer, in screen coordinates.(Inherited fromDragEventArgs.) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Forms.Components Namespace](N_Spotfire_Dxp_Forms_Components.md)