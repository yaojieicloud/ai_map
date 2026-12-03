# CustomVirtualColumnProducerVirtualColumnInputIdentifiers Class

| CustomVirtualColumnProducerVirtualColumnInputIdentifiers Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Implement this to contain[VirtualColumnInputIdentifier](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnInputIdentifier.md)objects to uniquely identify each input collection in this[VirtualColumnProducer](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer.md).
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.VirtualColumnsVirtualColumnProducerVirtualColumnInputIdentifiers](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer_VirtualColumnInputIdentifiers.md)Spotfire.Dxp.Application.ExtensionCustomVirtualColumnProducerVirtualColumnInputIdentifiersNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class VirtualColumnInputIdentifiers : VirtualColumnProducerVirtualColumnInputIdentifiers
```

The CustomVirtualColumnProducerVirtualColumnInputIdentifiers type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomVirtualColumnProducerVirtualColumnInputIdentifiers](M_Spotfire_Dxp_Application_Extension_CustomVirtualColumnProducer_VirtualColumnInputIdentifiers__ctor.md) | Initializes a new instance of type CustomVirtualColumnProducerVirtualColumnInputIdentifiers. This constructor must never be used. Instead, use CreateIdentifier(String). |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
Each[VirtualColumnProducer](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer.md)implementation should have an implementation of this inner class. Each[VirtualColumnInputIdentifier](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnInputIdentifier.md)should have a unique string within the identifiers in this class. The pattern is very similar to the pattern for[DocumentNodePropertyNames](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_PropertyNames.md). The[VirtualColumnInputIdentifier](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnInputIdentifier.md)is used to name 

             each VirtualColumnInputCollection when getting/setting them with the Get/SetInputs method.
## Examples

---

```csharp
An implementation of this class could look like: public new abstract class VirtualColumnInputIdentifiers : VirtualColumnProducer.VirtualColumnInputIdentifiers { internal static readonly VirtualColumnInputIdentifier XColumns = CreateIdentifier("XColumns"); internal static readonly VirtualColumnInputIdentifier YColumns = CreateIdentifier("YColumns"); }
```

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)