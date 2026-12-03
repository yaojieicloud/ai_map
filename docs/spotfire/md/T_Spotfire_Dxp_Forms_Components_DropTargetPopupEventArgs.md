# DropTargetPopupEventArgs Class

| DropTargetPopupEventArgs Class | Spotfire 15.1 API Reference |
| --- | --- |
Event data for events raised by the[DropTargetPopup](T_Spotfire_Dxp_Forms_Components_DropTargetPopup.md)and[DropTargetPopupItem](T_Spotfire_Dxp_Forms_Components_DropTargetPopupItem.md)classes.
## Inheritance Hierarchy

---
SystemObjectSystemEventArgsSystem.Windows.FormsDragEventArgsSpotfire.Dxp.Forms.ComponentsDropTargetPopupEventArgsNamespace:[Spotfire.Dxp.Forms.Components](N_Spotfire_Dxp_Forms_Components.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Forms.Components Namespace](N_Spotfire_Dxp_Forms_Components.md)