# InformationLinkParameterCreateReferencedParameter Method (Guid, String, Object)

| InformationLinkParameterCreateReferencedParameter Method (Guid, String, Object) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a newInformationLinkParameterthat represents a local parameter defined in the specified procedure element.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static InformationLinkParameter CreateReferencedParameter( Guid elementId, string parameterId, Object[] values )
```

##### Parameters
elementIdType:SystemGuidThe element id.parameterIdType:SystemStringThe parameter id.valuesType:SystemObjectThe values.
##### Return Value
Type:[InformationLinkParameter](T_Spotfire_Dxp_Data_Import_InformationLinkParameter.md)A newInformationLinkParameter.
## Remarks

---
The data type is derived from the values type ofvalues.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[InformationLinkParameter Class](T_Spotfire_Dxp_Data_Import_InformationLinkParameter.md)CreateReferencedParameter Overload[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)