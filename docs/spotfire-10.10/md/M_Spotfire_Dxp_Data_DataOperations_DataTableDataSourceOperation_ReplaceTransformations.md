# DataTableDataSourceOperationReplaceTransformations Method

| DataTableDataSourceOperationReplaceTransformations Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Replaces the current (if any)[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)s performed on the data read from the[DataTable](P_Spotfire_Dxp_Data_DataOperations_DataTableDataSourceOperation_DataTable.md),

            with the supplied transformations.Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void ReplaceTransformations( IEnumerable<DataTransformation> transformations )
```

##### Parameters
transformationsType:System.Collections.GenericIEnumerable[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)The new transformations.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if replacing the transformations is not possible. |

## Remarks

---
Before calling this method, validate that[CanReplaceTransformations](M_Spotfire_Dxp_Data_DataOperations_DataTableDataSourceOperation_CanReplaceTransformations.md)returnstrue.
To remove all transformations, supply an empty transformations parameter.

The data operation will be refreshed synchronously.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataTableDataSourceOperation Class](T_Spotfire_Dxp_Data_DataOperations_DataTableDataSourceOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)[DataTableDataSourceOperationGetTransformations](M_Spotfire_Dxp_Data_DataOperations_DataTableDataSourceOperation_GetTransformations.md)