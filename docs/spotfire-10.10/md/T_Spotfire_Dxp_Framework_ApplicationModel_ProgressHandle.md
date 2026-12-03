# ProgressHandle Class

| ProgressHandle Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a handle to a progress,[ProgressService](T_Spotfire_Dxp_Framework_ApplicationModel_ProgressService.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.ApplicationModelProgressHandleNamespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)