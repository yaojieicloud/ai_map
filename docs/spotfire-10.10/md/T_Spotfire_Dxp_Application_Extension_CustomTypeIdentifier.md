# CustomTypeIdentifier Class

| CustomTypeIdentifier Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
An instance of this class identifies a custom extension type.

            The identifier should be valid between versions of the extension, even if the

            actual extension type changes. ACustomTypeIdentifieris created

            by declaring a class that inherits from[CustomTypeIdentifiers](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifiers.md).
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)Spotfire.Dxp.Application.ExtensionCustomTypeIdentifierNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] public sealed class CustomTypeIdentifier : TypeIdentifier
```

The CustomTypeIdentifier type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Description](P_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier_Description.md) | Gets the description. Typically on the form "The 'My Component' is a [description of MyComponent]. It is a part of the 'My Components' add-in that can be downloaded from http://www.mycomponents.com.".(Inherited from[TypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md).) |
|   | [DisplayName](P_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier_DisplayName.md) | Gets the human readable name. Typically on the form "My Component".(Inherited from[TypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md).) |
|   | [Name](P_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier_Name.md) | Gets the name. Typically on the form "MyCompany.MyComponent".(Inherited from[TypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Implements ISerializable.(Inherited from[TypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md).) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)[Spotfire.Dxp.Application.ExtensionCustomTypeIdentifiers](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifiers.md)