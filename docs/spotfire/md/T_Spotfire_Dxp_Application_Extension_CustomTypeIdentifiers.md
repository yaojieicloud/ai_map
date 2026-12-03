# CustomTypeIdentifiers Class

| CustomTypeIdentifiers Class | Spotfire 15.1 API Reference |
| --- | --- |
Base class for custom type identifier definitions.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Framework.DocumentModelTypeIdentifiers](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifiers.md)Spotfire.Dxp.Application.ExtensionCustomTypeIdentifiersNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class CustomTypeIdentifiers : TypeIdentifiers
```

The CustomTypeIdentifiers type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomTypeIdentifiers](M_Spotfire_Dxp_Application_Extension_CustomTypeIdentifiers__ctor.md) | Initializes a new instance of the CustomTypeIdentifiers class. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateTypeIdentifier(String, String, String)](M_Spotfire_Dxp_Application_Extension_CustomTypeIdentifiers_CreateTypeIdentifier.md) | Creates a new custom type identifier. The identifier must have a unique name on the form "MyCompany.MyComponent". Furthermore, it should have a displayName that is a localized human readable name of the type. The description should describe what the type is for, and how to get it when it is missing. |
|   | [CreateTypeIdentifier(String, String, String, Boolean)](M_Spotfire_Dxp_Application_Extension_CustomTypeIdentifiers_CreateTypeIdentifier_1.md) | Creates a new custom type identifier. The identifier must have a unique name on the form "MyCompany.MyComponent". Furthermore, it should have a displayName that is a localized human readable name of the type. The description should describe what the type is for, and how to get it when it is missing. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Examples

---
The following example shows how to declare two custom type identifiers.C#
```csharp
public abstract class MyTypeIdentifiers : CustomTypeIdentifiers { public static readonly CustomTypeIdentifier MyComponent = CreateTypeIdentifier( "MyCompany.MyComponent", "My Component", "The 'My Component' is a [description of MyComponent]. It is a part of the 'My Components' add-in that can be downloaded from http://www.mycomponents.com."); public static readonly CustomTypeIdentifier MyOtherComponent = CreateTypeIdentifier( "MyCompany.MyOtherComponent", "My Other Component", "The 'My Other Component' is a [description of MyOtherComponent]. It is a part of the 'My Components' add-in that can be downloaded from http://www.mycomponents.com."); }
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)