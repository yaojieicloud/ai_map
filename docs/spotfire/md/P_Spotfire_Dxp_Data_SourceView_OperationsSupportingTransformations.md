# SourceViewOperationsSupportingTransformations Property

| SourceViewOperationsSupportingTransformations Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets all[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)s that can have[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)s,

            using the utility class[DataOperationSupportingTransformations](T_Spotfire_Dxp_Data_DataOperations_DataOperationSupportingTransformations.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[SourceView Class](T_Spotfire_Dxp_Data_SourceView.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)