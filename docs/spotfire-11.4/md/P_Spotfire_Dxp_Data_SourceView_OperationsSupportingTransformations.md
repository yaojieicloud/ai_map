# SourceViewOperationsSupportingTransformations Property

| SourceViewOperationsSupportingTransformations Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets all[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)s that can have[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)s,

            using the utility class[DataOperationSupportingTransformations](T_Spotfire_Dxp_Data_DataOperations_DataOperationSupportingTransformations.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[SourceView Class](T_Spotfire_Dxp_Data_SourceView.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)