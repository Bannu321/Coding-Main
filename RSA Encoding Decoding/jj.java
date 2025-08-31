class veh{
    veh(){
        System.out.println("veh cre");
    }
    veh(String type){
        System.out.println(type + "veh cre");
    }
}

class jj{
    public static void main(String[] args){
        veh v1 = new veh();
        veh v2 = new veh("car");
    }
}