# InformationLinkOnDemandOperationReplaceTransformations Method

| InformationLinkOnDemandOperationReplaceTransformations Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Replaces the current (if any)[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)s performed when data is loaded,

            with the supplied transformations.Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Before calling this method, validate that[CanReplaceTransformations](M_Spotfire_Dxp_Data_DataOperations_InformationLinkOnDemandOperation_CanReplaceTransformations.md)returnstrue.
To remove all transformations, supply an empty transformations parameter.

The data operation will be refreshed synchronously, which includes reading data from the Information Link.

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[InformationLinkOnDemandOperation Class](T_Spotfire_Dxp_Data_DataOperations_InformationLinkOnDemandOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)[InformationLinkOnDemandOperationGetTransformations](M_Spotfire_Dxp_Data_DataOperations_InformationLinkOnDemandOperation_GetTransformations.md)