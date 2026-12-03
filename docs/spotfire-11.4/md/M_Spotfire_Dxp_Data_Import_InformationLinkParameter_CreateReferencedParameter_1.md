# InformationLinkParameterCreateReferencedParameter Method (String, String, Object)

| InformationLinkParameterCreateReferencedParameter Method (String, String, Object) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
Creates a newInformationLinkParameterthat represents a local parameter defined in the specified procedure element.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use the overload with a Guid elementId instead.")] public static InformationLinkParameter CreateReferencedParameter( string elementId, string parameterId, Object[] values )
```

##### Parameters
elementIdType:SystemStringThe element id.parameterIdType:SystemStringThe parameter id.valuesType:SystemObjectThe values.
##### Return Value
Type:[InformationLinkParameter](T_Spotfire_Dxp_Data_Import_InformationLinkParameter.md)A newInformationLinkParameter.
## Remarks

---
The data type is derived from the values type ofvalues.
## Version Information

---

##### 
Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[InformationLinkParameter Class](T_Spotfire_Dxp_Data_Import_InformationLinkParameter.md)CreateReferencedParameter Overload[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)