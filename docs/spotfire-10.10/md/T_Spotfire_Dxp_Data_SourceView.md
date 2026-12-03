# SourceView Class

| SourceView Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
This class describes operations performed on a[DataTable](T_Spotfire_Dxp_Data_DataTable.md).

            The SourceView consists of[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)s and the columns returned by[AdditionalDataColumns](P_Spotfire_Dxp_Data_SourceView_AdditionalDataColumns.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataSourceViewNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class SourceView
```

The SourceView type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AdditionalDataColumns](P_Spotfire_Dxp_Data_SourceView_AdditionalDataColumns.md) | Gets the additional DataColumns added to the final data table after LastOperation. |
|   | [LastOperation](P_Spotfire_Dxp_Data_SourceView_LastOperation.md) | Gets the last DataOperation that has been performed on the data table. |
|   | [OperationsSupportingTransformations](P_Spotfire_Dxp_Data_SourceView_OperationsSupportingTransformations.md) | Gets all DataOperations that can have DataTransformations, using the utility class DataOperationSupportingTransformations. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddColumnsAfter](M_Spotfire_Dxp_Data_SourceView_AddColumnsAfter.md) | Adds columns after the specified operation. |
|   | [AddRowsAfter](M_Spotfire_Dxp_Data_SourceView_AddRowsAfter.md) | Adds rows after the specified operation. |
|   | [AddTransformationAfter](M_Spotfire_Dxp_Data_SourceView_AddTransformationAfter.md) | Adds a transformation after the specified operation. |
|   | [AddTransformationsAfter](M_Spotfire_Dxp_Data_SourceView_AddTransformationsAfter.md) | Adds transformations after the specified operation. |
|   | [CanAddColumnsAfter](M_Spotfire_Dxp_Data_SourceView_CanAddColumnsAfter.md) | Checks whether it is possible to add columns after the specified operation. |
|   | [CanAddRowsAfter](M_Spotfire_Dxp_Data_SourceView_CanAddRowsAfter.md) | Checks whether it is possible to add rows after the specified operation. |
|   | [CanAddTransformationsAfter](M_Spotfire_Dxp_Data_SourceView_CanAddTransformationsAfter.md) | Checks whether it is possible to add transformations after the specified operation. |
|   | [CanRemoveOperation](M_Spotfire_Dxp_Data_SourceView_CanRemoveOperation.md) | Checks whether the specified DataOperation can be removed. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [GetAllOperationsT](M_Spotfire_Dxp_Data_SourceView_GetAllOperations__1.md) | Gets all DataOperations of a certain type. |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [RemoveOperation](M_Spotfire_Dxp_Data_SourceView_RemoveOperation.md) | Removes the specified DataOperation. As a side effect, other operations may be removed as well, e.g., an add rows operation will implicitly be removed when removing either of its source inputs. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
The content of the SourceView is only valid as long as the data table structure is not modified,

            i.e. as long as the set of[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)s is the same, otherwise the behavior is undefined.

            Examples of invalidating modifications include adding rows/columns or transformations to the data table,

            removing operations, as well as e.g. freezing calculated columns. If such modifications have been

            made, and further operations are to be done on a source view instance, then a new instance must be

            generated for the data table. (Some methods return such a new instance directly, for

            convenience.)
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)