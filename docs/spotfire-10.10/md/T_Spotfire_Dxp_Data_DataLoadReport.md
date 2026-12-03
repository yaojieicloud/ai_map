# DataLoadReport Class

| DataLoadReport Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Captured error messages during load of (typically linked) data.
            This can be retrieved from the[LoadReport](P_Spotfire_Dxp_Data_DataManager_LoadReport.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataLoadReportNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public class DataLoadReport
```

The DataLoadReport type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Errors](P_Spotfire_Dxp_Data_DataLoadReport_Errors.md) | Gets a readonly list of all messages at the "Error" level. |
|   | [Items](P_Spotfire_Dxp_Data_DataLoadReport_Items.md) | Gets a readonly list of all items in the report. |
|   | [Messages](P_Spotfire_Dxp_Data_DataLoadReport_Messages.md) | Gets a readonly list of all messages in the report. |
|   | [Notices](P_Spotfire_Dxp_Data_DataLoadReport_Notices.md) | Gets a readonly list of all messages at the "Notice" level. |
|   | [Sections](P_Spotfire_Dxp_Data_DataLoadReport_Sections.md) | Gets a readonly list of all report section headers. |
|   | [Warnings](P_Spotfire_Dxp_Data_DataLoadReport_Warnings.md) | Gets a readonly list of all messages at the "Warning" level. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Fields

---

|   | Name | Description |
| --- | --- | --- |
|   | [Error](F_Spotfire_Dxp_Data_DataLoadReport_Error.md) | A fatal error. |
|   | [Notice](F_Spotfire_Dxp_Data_DataLoadReport_Notice.md) | A harmless change from the original data set, such as a renamed column. |
|   | [Section](F_Spotfire_Dxp_Data_DataLoadReport_Section.md) | A report section header. |
|   | [Warning](F_Spotfire_Dxp_Data_DataLoadReport_Warning.md) | A non-fatal error, such as an operation failure, or a column becoming invalid. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)