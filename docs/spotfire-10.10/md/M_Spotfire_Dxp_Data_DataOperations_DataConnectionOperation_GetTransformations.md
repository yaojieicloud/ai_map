# DataConnectionOperationGetTransformations Method

| DataConnectionOperationGetTransformations Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets a copy of the[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)s performed on the result of the[DataConnectionOperation](T_Spotfire_Dxp_Data_DataOperations_DataConnectionOperation.md)output.Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public IList<DataTransformation> GetTransformations()
```

##### Return Value
Type:IList[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)A list of data transformations.
## Remarks

---
The list may be empty if no transformations exist, or if this operation is used for external data.
After modifying the list, use ReplaceTransformations(IEnumerableDataTransformation) to apply changes.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8
## See Also

---

##### Reference
[DataConnectionOperation Class](T_Spotfire_Dxp_Data_DataOperations_DataConnectionOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)