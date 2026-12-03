# ProgressHandle Class

| ProgressHandle Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a handle to a progress,[ProgressService](T_Spotfire_Dxp_Framework_ApplicationModel_ProgressService.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.ApplicationModelProgressHandleNamespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class ProgressHandle
```

The ProgressHandle type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Description](P_Spotfire_Dxp_Framework_ApplicationModel_ProgressHandle_Description.md) | Gets the description of this ProgressHandle. The description of a Progress is a user-friendly description, which is represented in the user interface associated with the operation progress (e.g. a progress dialog). |
|   | [IsCanceled](P_Spotfire_Dxp_Framework_ApplicationModel_ProgressHandle_IsCanceled.md) | Gets a value indicating whether cancellation has been requested for this instance or not. |
|   | [Title](P_Spotfire_Dxp_Framework_ApplicationModel_ProgressHandle_Title.md) | Gets the title of this ProgressHandle. The title of a Progress is a user-friendly description, which is represented in the user interface associated with the operation progress (e.g. a progress dialog). |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Cancel](M_Spotfire_Dxp_Framework_ApplicationModel_ProgressHandle_Cancel.md) | Flag the progress for cancellation. Note that the progress operation might not be canceled immediately. |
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
[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)