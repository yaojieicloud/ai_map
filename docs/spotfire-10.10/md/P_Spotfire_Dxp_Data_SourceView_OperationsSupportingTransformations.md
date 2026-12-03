# SourceViewOperationsSupportingTransformations Property

| SourceViewOperationsSupportingTransformations Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets all[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)s that can have[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)s,

            using the utility class[DataOperationSupportingTransformations](T_Spotfire_Dxp_Data_DataOperations_DataOperationSupportingTransformations.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public IReadOnlyList<DataOperationSupportingTransformations> OperationsSupportingTransformations { get; }
```

##### Property Value
Type:IReadOnlyList[DataOperationSupportingTransformations](T_Spotfire_Dxp_Data_DataOperations_DataOperationSupportingTransformations.md)
## Remarks

---
Examples of[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)s that can have[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)s include[DataTransformationsOperation](T_Spotfire_Dxp_Data_DataOperations_DataTransformationsOperation.md),[DataSourceOperation](T_Spotfire_Dxp_Data_DataOperations_DataSourceOperation.md),[DataTableDataSourceOperation](T_Spotfire_Dxp_Data_DataOperations_DataTableDataSourceOperation.md),[DataFunctionOperation](T_Spotfire_Dxp_Data_DataOperations_DataFunctionOperation.md), and[InformationLinkOnDemandOperation](T_Spotfire_Dxp_Data_DataOperations_InformationLinkOnDemandOperation.md).
This is a convenience method, which traverses the tree of operations, only including those operations that may have DataTransformations. The operation that was performed last is last in the returned list. If structure is important, then use LastOperation to traverse the tree.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[SourceView Class](T_Spotfire_Dxp_Data_SourceView.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)