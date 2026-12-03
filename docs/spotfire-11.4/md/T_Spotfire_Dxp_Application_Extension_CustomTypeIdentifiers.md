# CustomTypeIdentifiers Class

| CustomTypeIdentifiers Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Base class for custom type identifier definitions.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Framework.DocumentModelTypeIdentifiers](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifiers.md)Spotfire.Dxp.Application.ExtensionCustomTypeIdentifiersNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
|   | [CreateTypeIdentifier](M_Spotfire_Dxp_Application_Extension_CustomTypeIdentifiers_CreateTypeIdentifier.md) | Creates a new custom type identifier. The identifier must have a unique name on the form "MyCompany.MyComponent". Furthermore, it should have a displayName that is a localized human readable name of the type. The description should describe what the type is for, and how to get it when it is missing. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)