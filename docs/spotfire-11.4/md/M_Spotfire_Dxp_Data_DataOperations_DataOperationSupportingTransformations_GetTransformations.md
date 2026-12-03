# DataOperationSupportingTransformationsGetTransformations Method

| DataOperationSupportingTransformationsGetTransformations Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets a copy of the[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)s performed by the[DataOperation](P_Spotfire_Dxp_Data_DataOperations_DataOperationSupportingTransformations_DataOperation.md).Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
The list may be empty if no transformations exist.
After modifying the list, use ReplaceTransformations(IEnumerableDataTransformation) to apply changes.

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataOperationSupportingTransformations Class](T_Spotfire_Dxp_Data_DataOperations_DataOperationSupportingTransformations.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)