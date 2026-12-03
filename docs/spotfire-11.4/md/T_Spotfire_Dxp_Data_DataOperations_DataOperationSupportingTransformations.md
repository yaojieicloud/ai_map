# DataOperationSupportingTransformations Class

| DataOperationSupportingTransformations Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Utility wrapper for accessing[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)s 

            that may have[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)s.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.DataOperationsDataOperationSupportingTransformationsNamespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public sealed class DataOperationSupportingTransformations
```

The DataOperationSupportingTransformations type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataOperation](P_Spotfire_Dxp_Data_DataOperations_DataOperationSupportingTransformations_DataOperation.md) | Gets the underlying DataOperation. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CanReplaceTransformations](M_Spotfire_Dxp_Data_DataOperations_DataOperationSupportingTransformations_CanReplaceTransformations.md) | Checks whether it is possible to replace transformations by calling ReplaceTransformations(IEnumerableDataTransformation). |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetTransformations](M_Spotfire_Dxp_Data_DataOperations_DataOperationSupportingTransformations_GetTransformations.md) | Gets a copy of the DataTransformations performed by the DataOperation. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [ReplaceTransformations](M_Spotfire_Dxp_Data_DataOperations_DataOperationSupportingTransformations_ReplaceTransformations.md) | Replaces the current (if any) DataTransformations performed by the DataOperation, with the supplied transformations. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)