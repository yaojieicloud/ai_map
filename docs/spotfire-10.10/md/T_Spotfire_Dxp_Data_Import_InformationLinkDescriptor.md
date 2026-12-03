# InformationLinkDescriptor Class

| InformationLinkDescriptor Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Container class for information around InformationLink.[InformationModelElementDescriptor](T_Spotfire_Dxp_Data_Import_InformationModelElementDescriptor.md)for information on common element properties.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.ImportInformationModelElementDescriptor](T_Spotfire_Dxp_Data_Import_InformationModelElementDescriptor.md)Spotfire.Dxp.Data.ImportInformationLinkDescriptorNamespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class InformationLinkDescriptor : InformationModelElementDescriptor
```

The InformationLinkDescriptor type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Description](P_Spotfire_Dxp_Data_Import_InformationModelElementDescriptor_Description.md) | Get a description of the element.(Inherited from[InformationModelElementDescriptor](T_Spotfire_Dxp_Data_Import_InformationModelElementDescriptor.md).) |
|   | [FilterParameters](P_Spotfire_Dxp_Data_Import_InformationLinkDescriptor_FilterParameters.md) | Get a read only list of the filter parameters for the InformationLink. |
|   | [Id](P_Spotfire_Dxp_Data_Import_InformationModelElementDescriptor_Id.md) | Obsolete.Get the element identifier.(Inherited from[InformationModelElementDescriptor](T_Spotfire_Dxp_Data_Import_InformationModelElementDescriptor.md).) |
|   | [Identifier](P_Spotfire_Dxp_Data_Import_InformationModelElementDescriptor_Identifier.md) | Gets the element identifier.(Inherited from[InformationModelElementDescriptor](T_Spotfire_Dxp_Data_Import_InformationModelElementDescriptor.md).) |
|   | [Name](P_Spotfire_Dxp_Data_Import_InformationModelElementDescriptor_Name.md) | Get the element name.(Inherited from[InformationModelElementDescriptor](T_Spotfire_Dxp_Data_Import_InformationModelElementDescriptor.md).) |
|   | [NamedParameters](P_Spotfire_Dxp_Data_Import_InformationLinkDescriptor_NamedParameters.md) | Get a read only list of the named parameters for the InformationLink. |
|   | [Path](P_Spotfire_Dxp_Data_Import_InformationModelElementDescriptor_Path.md) | Get current path for the element.(Inherited from[InformationModelElementDescriptor](T_Spotfire_Dxp_Data_Import_InformationModelElementDescriptor.md).) |
|   | [Properties](P_Spotfire_Dxp_Data_Import_InformationModelElementDescriptor_Properties.md) | Get element metadata as a read only Dictionary of key value pairs.(Inherited from[InformationModelElementDescriptor](T_Spotfire_Dxp_Data_Import_InformationModelElementDescriptor.md).) |
|   | [ReferencedParameters](P_Spotfire_Dxp_Data_Import_InformationLinkDescriptor_ReferencedParameters.md) | Get a read only list of the referenced parameters for the InformationLink. That is, parameters for procedures referenced by the InformationLink. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetReferencedElementDescriptor(Guid)](M_Spotfire_Dxp_Data_Import_InformationLinkDescriptor_GetReferencedElementDescriptor.md) | Get descriptor for element referenced by the InformationLink. |
|   | [GetReferencedElementDescriptor(String)](M_Spotfire_Dxp_Data_Import_InformationLinkDescriptor_GetReferencedElementDescriptor_1.md) | Obsolete.Get descriptor for element referenced by the InformationLink. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)