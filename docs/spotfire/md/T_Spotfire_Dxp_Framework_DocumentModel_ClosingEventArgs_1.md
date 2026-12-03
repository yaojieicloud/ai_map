# ClosingEventArgsT Class

| ClosingEventArgsT Class | Spotfire 15.1 API Reference |
| --- | --- |
Event arguments used for events that signal that the document is about to be closed.
## Inheritance Hierarchy

---
SystemObjectSystemEventArgsSpotfire.Dxp.Framework.DocumentModelClosingEventArgsTNamespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public class ClosingEventArgs<T> : EventArgs where T : DocumentNode
```

##### Type Parameters
T
The ClosingEventArgsT type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddCloseAction](M_Spotfire_Dxp_Framework_DocumentModel_ClosingEventArgs_1_AddCloseAction.md) | Adds a delegate for actions to take when closing the Document. This shall typically dispose external event handlers. |
|   | [Cancel](M_Spotfire_Dxp_Framework_DocumentModel_ClosingEventArgs_1_Cancel.md) | Signals that the closing of the document shall be canceled. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)