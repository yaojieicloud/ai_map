# DataRelationExpression Property

| DataRelationExpression Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the expression used to define the relation.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public string Expression { get; set; }
```

##### Property Value
Type:String
## Remarks

---
If the expression is F=H and one of the subexpressions, say H, has return type string while the other do not

            this operation will rewrite the expression so H is casted to F:s datatype. This differs from how other expressions

            work in dxp as string is not normally implicitly casted to other datatypes but is needed for API-compatibility here.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataRelation Class](T_Spotfire_Dxp_Data_DataRelation.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)