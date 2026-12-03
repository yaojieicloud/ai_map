# ShortFormattingSymbol Class

| ShortFormattingSymbol Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a symbol to substitute a power of 10,

            used when formatting with short number format.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.FormattersShortFormattingSymbolNamespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(4, 0)] public sealed class ShortFormattingSymbol : ISerializable, IComparable<ShortFormattingSymbol>
```

The ShortFormattingSymbol type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ShortFormattingSymbol](M_Spotfire_Dxp_Data_Formatters_ShortFormattingSymbol__ctor.md) | Initializes a new instance of the ShortFormattingSymbol class with the specified symbol substituting a power of 10, specified by exponent. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Exponent](P_Spotfire_Dxp_Data_Formatters_ShortFormattingSymbol_Exponent.md) | Gets the substituted power of 10. |
|   | [Symbol](P_Spotfire_Dxp_Data_Formatters_ShortFormattingSymbol_Symbol.md) | Gets the substituting symbol string. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equals](M_Spotfire_Dxp_Data_Formatters_ShortFormattingSymbol_Equals.md) | Determines whether the specified Object is equal to this ShortFormattingSymbol.(OverridesObjectEquals(Object).) |
|   | [GetHashCode](M_Spotfire_Dxp_Data_Formatters_ShortFormattingSymbol_GetHashCode.md) | Returns a hash code for this ShortFormattingSymbol.(OverridesObjectGetHashCode.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | IComparableShortFormattingSymbolCompareTo | Compares this ShortFormattingSymbol to the specified ShortFormattingSymbol, and returns -1 if the other exponent is greater, 0 if it is equal and 1 if it is less. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)