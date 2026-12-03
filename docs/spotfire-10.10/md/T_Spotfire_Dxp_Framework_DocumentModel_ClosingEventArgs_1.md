# ClosingEventArgsT Class

| ClosingEventArgsT Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Event arguments used for events that signal that the document is about to be closed.
## Inheritance Hierarchy

---
SystemObjectSystemEventArgsSpotfire.Dxp.Framework.DocumentModelClosingEventArgsTNamespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)