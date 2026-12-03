# VirtualColumnProducerVirtualColumnInputIdentifiers Class

| VirtualColumnProducerVirtualColumnInputIdentifiers Class | Spotfire 15.1 API Reference |
| --- | --- |
Implement this to contain[VirtualColumnInputIdentifier](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnInputIdentifier.md)objects to uniquely identify each input collection in this[VirtualColumnProducer](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.VirtualColumnsVirtualColumnProducerVirtualColumnInputIdentifiers[Spotfire.Dxp.Application.ExtensionCustomVirtualColumnProducerVirtualColumnInputIdentifiers](T_Spotfire_Dxp_Application_Extension_CustomVirtualColumnProducer_VirtualColumnInputIdentifiers.md)Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class VirtualColumnInputIdentifiers
```

The VirtualColumnProducerVirtualColumnInputIdentifiers type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateIdentifier](M_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer_VirtualColumnInputIdentifiers_CreateIdentifier.md) | Use this to create a new VirtualColumnInputIdentifier |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)