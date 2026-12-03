# SourceViewAddTransformationsAfter Method

| SourceViewAddTransformationsAfter Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds transformations after the specifiedoperation.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public SourceView AddTransformationsAfter( DataOperation operation, IEnumerable<DataTransformation> transformations )
```

##### Parameters
operationType:[Spotfire.Dxp.Data.DataOperationsDataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)The operation to add transformations after.transformationsType:System.Collections.GenericIEnumerable[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)The transformations to add.
##### Return Value
Type:[SourceView](T_Spotfire_Dxp_Data_SourceView.md)The resulting source view containing the newly added[DataTransformationsOperation](T_Spotfire_Dxp_Data_DataOperations_DataTransformationsOperation.md).
## Remarks

---
Before calling this method, validate that[CanAddTransformationsAfter(DataOperation)](M_Spotfire_Dxp_Data_SourceView_CanAddTransformationsAfter.md)returnstrue.
Note that it is not possible to supply transformations with no elements.

The original source view object is not updated. Instead, a new source view object is returned from this method. Any further operations on the source view should be performed on this new instance.

The affected operations will be refreshed synchronously.

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10
## See Also

---

##### Reference
[SourceView Class](T_Spotfire_Dxp_Data_SourceView.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)